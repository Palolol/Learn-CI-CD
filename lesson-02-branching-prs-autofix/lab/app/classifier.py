"""Plain-code incident classifier, severity(), R0-R4 lanes, and Gate 1 policy.

Core lesson ("Code first, AI last"):
  - NO AI model decides what type an incident is or how severe it is.
  - Pure deterministic functions + unit tests make the same decision every time.
  - Only `defect` and `regression` may ever enter lane R1 (AI Draft PR).
"""

# 10 incident types mapped by alert name (unknown -> "unclassified")
INCIDENT_TABLE = {
    "ThrottlingSpike": "abuse",
    "PasswordAccountCreatedInProd": "security",
    "DeployErrorSpike": "regression",
    "TypeError": "defect",
    "ReferenceError": "defect",
    "ApiLatencySloBurn": "performance",
    "KhqrGatewayTimeout": "dependency",
    "PostgresDown": "infra",
    "BackupStale": "data",
    "NotificationOutboxStuck": "domain",
    "Scanner404Flood": "noise",
}

AI_ELIGIBLE_TYPES = {"defect", "regression"}


def classify(alert_name: str) -> str:
    """Map an alert name to one of 10 types (or 'unclassified')."""
    return INCIDENT_TABLE.get(alert_name, "unclassified")


def severity(
    *,
    env: str,
    incident_type: str,
    users_affected: int,
    failing_share: float,
    money_or_data: bool = False,
) -> str:
    """Pure function returning SEV1..SEV4 from concrete numbers (no AI!)."""
    # A suspected security compromise is SEV1 everywhere (even dev!)
    if incident_type == "security":
        return "SEV1"

    if incident_type == "noise":
        return "SEV4"

    if users_affected >= 50 or failing_share >= 0.5:
        sev = "SEV1"
    elif users_affected >= 5 or failing_share >= 0.1 or (money_or_data and env == "prod"):
        sev = "SEV2"
    else:
        sev = "SEV3"

    # Dev never wakes anyone up: cap non-security incidents on dev at SEV3
    if env != "prod" and sev in {"SEV1", "SEV2"}:
        return "SEV3"
    return sev


def response_lane(incident_type: str, sev: str) -> str:
    """Pick the response lane (R0-R4). Only R1 uses an AI model."""
    if incident_type == "noise" or sev == "SEV4":
        return "R4 (Suppress — auto-resolve)"
    if incident_type in {"data"}:
        return "R3 (Human-led)"
    if incident_type == "security":
        return "R0 then R3 (Runbook -> Human-led)"
    if incident_type == "abuse":
        return "R0 then R3" if sev == "SEV1" else "R0 (Runbook)"
    if incident_type == "regression":
        return "R0 rollback, R1 (Fix PR)" if sev in {"SEV1", "SEV2"} else "R1 (Fix PR)"
    if incident_type == "defect":
        return "R1, R3" if sev == "SEV1" else "R1 (Fix PR)"
    if incident_type in {"performance", "dependency"}:
        return "R2, R3" if sev == "SEV1" else "R2 (Diagnose)"
    if incident_type == "infra":
        return "R0 then R3" if sev == "SEV1" else "R2 (Diagnose)"
    return "R3 (Human-led)"


def gate1_auto_fire(incident: dict, *, autofire_mode: str = "dev") -> tuple:
    """Gate 1: decide whether an AI Fix PR session may start automatically.

    Returns (allowed: bool, reason: str).
    """
    env = incident.get("env", "dev")
    itype = classify(incident.get("alert_name", ""))
    sev = severity(
        env=env,
        incident_type=itype,
        users_affected=incident.get("users_affected", 0),
        failing_share=incident.get("failing_share", 0.0),
        money_or_data=incident.get("money_or_data", False),
    )

    if autofire_mode == "off":
        return False, "AGENT_AUTOFIRE is off"
    if env == "prod" and autofire_mode != "prod":
        return False, "Auto-fire disabled for prod"
    if itype not in AI_ELIGIBLE_TYPES:
        return False, f"Type '{itype}' is not eligible for AI (only defect/regression)"
    if incident.get("attempts", 0) >= 2:
        return False, "Max attempts reached (needs human)"
    if incident.get("daily_runs", 0) >= 3 or incident.get("monthly_runs", 0) >= 15:
        return False, "Run cap reached (3/day or 15/month)"
    if incident.get("breaker_open", False):
        return False, "Circuit breaker open (too many Wrong ratings)"

    events = incident.get("events", 0)
    users = incident.get("users_affected", 0)
    ips = incident.get("unique_ips", 0)
    minutes = incident.get("minutes_since_first_seen", 0)

    if sev == "SEV1":
        if events >= 3 and users >= 2 and ips >= 3:
            return True, "SEV1 persistence check passed (no 10-min wait)"
        return False, "SEV1 persistence not met (need 3 events, 2 users, 3 IPs)"

    # --- TRY IT #1 (Relax persistence rule and watch tests catch it!) ---
    # Comment out the `if` line below and uncomment the relaxed line, then run:
    #   python3 scripts/run_lesson2_checks.py
    if events >= 5 and users >= 2 and ips >= 3 and minutes >= 10:
    # if events >= 1:
        return True, "Policy passed -> Gate 1 APPROVED (lane R1: Draft PR)"
    return False, "Persistence not met (need 5 events, 2 users, 3 IPs, 10 min)"
