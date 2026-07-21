from enum import Enum


class ProcurementStatus(str, Enum):
    CREATED = "created"
    PLANNING = "planning"
    RESEARCHING = "researching"
    COMPATIBILITY = "compatibility"
    RANKING = "ranking"
    FORECASTING = "forecasting"
    DECISION = "decision"
    MONITORING = "monitoring"
    EXECUTING = "executing"
    COMPLETED = "completed"
    FAILED = "failed"


class DecisionType(str, Enum):
    BUY = "buy"
    WAIT = "wait"
    MONITOR = "monitor"


class ProcurementDomain(str, Enum):
    GAMING_PC = "gaming_pc"
    CLOUD = "cloud"
    SAAS = "saas"
    ENTERPRISE = "enterprise"


class ResearchSource(str, Enum):
    AMAZON = "amazon"
    MDCOMPUTERS = "mdcomputers"
    PRIMEABGB = "primeabgb"
    PCPRICETRACKER = "pcpricetracker"