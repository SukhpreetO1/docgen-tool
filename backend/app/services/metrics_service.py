from prometheus_client import (
    Counter,
    Histogram,
    Gauge,
    start_http_server
)
import time

# Counters
DOC_RUNS_TOTAL = Counter(
    "docgen_runs_total",
    "Total documentation runs"
)

DOC_RUNS_FAILED = Counter(
    "docgen_runs_failed_total",
    "Total failed documentation runs"
)

ERRORS_TOTAL = Counter(
    "docgen_errors_total",
    "Total errors"
)

# Histograms
DOC_RUN_DURATION = Histogram(
    "docgen_run_duration_seconds",
    "Time spent generating documentation"
)

# Gauges
PROJECTS_TOTAL = Gauge(
    "docgen_projects_total",
    "Total detected projects"
)

WATCH_PATHS_TOTAL = Gauge(
    "docgen_active_watch_paths",
    "Total active watch paths"
)

START_TIME = time.time()

def uptime_seconds():
    return time.time() - START_TIME
