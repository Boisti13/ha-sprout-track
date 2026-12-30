"""Constants for the Sprout Track integration."""

from __future__ import annotations

from datetime import timedelta

DOMAIN = "sprout_track"

API_PATH = "/api/hooks/v1"
REQUEST_TIMEOUT = 15
# A new entry sent with an externalId is tried once more if the answer got
# lost (timeout, connection dropped): the server then knows the ID and
# doesn't log it twice. Never without one.
WRITE_RETRIES = 1
WRITE_RETRY_DELAY = 2.0  # seconds
EXTERNAL_ID_PREFIX = "ha-sprout-track:"

CONF_SCAN_INTERVAL = "scan_interval"
DEFAULT_SCAN_INTERVAL = 60
MIN_SCAN_INTERVAL = 15
MAX_SCAN_INTERVAL = 3600

# Measurements (weight, height, ...) change rarely; fetch them less often
# than the status so a family with several babies stays far below the
# API's 60 reads per minute.
MEASUREMENT_INTERVAL = timedelta(minutes=15)

# Medicines and supplements: the doses of each kind are fetched when the
# status shows a new one, and with the measurements (to catch edits and
# deletions); the list of medicines with the measurements too.
DOSE_KINDS = ("medicine", "supplement")
DOSE_HISTORY = timedelta(days=30)
# Activity lists: newer Sprout Track pages through them (up to 200 per page,
# with nextCursor); 1.6.x sends at most 50 of a type and no cursor, so a
# full page of 50 there means older entries were cut off.
PAGE_LIMIT = 200
LEGACY_PAGE_LIMIT = 50
MAX_PAGES = 3  # per list and update, to stay within the API's read limit
# Sprout Track sends minimum gaps between doses from 1.6.9 on
DOSE_GAP_ISSUE_URL = "https://github.com/Oak-and-Sprout/sprout-track/releases/tag/1.6.9"
# A full page of doses means older ones were cut off; those are kept from
# earlier fetches (and saved across restarts) instead of being forgotten.
DOSE_STORE_VERSION = 1
DOSE_STORE_DELAY = 10  # seconds to gather changes before writing the file
FEED_HISTORY = timedelta(hours=24)  # covers today and the last 24 hours
# Last dirty diaper: the status only names the last diaper of any kind, so
# the diapers are fetched (when the status shows a new one, and with the
# measurements) and the newest dirty one is picked out. One that is older
# than everything fetched is kept from before (and saved across restarts).
DIAPER_HISTORY = timedelta(days=30)
DIRTY_DIAPER_TYPES = ("DIRTY", "BOTH")

# A baby or medicine Sprout Track stops listing keeps its device and
# entities (unavailable) this long before they are removed, so one odd
# answer (an empty list during a server update, a medicine switched off for
# a day) doesn't throw away entity IDs, names and history.
REMOVE_AFTER = timedelta(hours=24)

# Attribute values Sprout Track sends as fixed words (WET, NIGHT_SLEEP,
# Breast Milk ...): shown as lowercase options (wet, night_sleep,
# breast_milk), translated in the UI. Anything else (a custom bath type)
# stays as Sprout Track sent it.
ATTRIBUTE_VALUES = {
    "feed_type": ("BREAST", "BOTTLE", "SOLIDS"),
    "bottle_type": ("Formula", "Breast Milk", "Formula/Breast", "Milk", "Other"),
    "diaper_type": ("WET", "DIRTY", "BOTH", "DRY"),
    "sleep_type": ("NAP", "NIGHT_SLEEP"),
    "bath_type": ("Full Bath", "Sponge Bath", "Wipe Down"),
    "side": ("LEFT", "RIGHT"),
}

MANUFACTURER = "Sprout Track"

# Undo: the last entry logged from Home Assistant (per baby) can be deleted
# again within this time; later, a stray press of an undo button does nothing.
UNDO_WINDOW = timedelta(hours=1)
# Every activity type the API knows (for deleting one by its ID)
ACTIVITY_TYPES = (
    "feed",
    "diaper",
    "sleep",
    "note",
    "pump",
    "play",
    "bath",
    "measurement",
    "medicine",
    "supplement",
    "food",
)
