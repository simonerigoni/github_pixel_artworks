# Config
#
# python -m github_pixel_artworks.config
"""Every named constant of github-pixel-artworks, grouped by what it is about.

The modules that use a constant import it from here; the public ones are still
importable from their original modules too.
"""

import re
from pathlib import Path

from .pattern_data import PATTERN_FONT as PATTERN_FONT
from .pattern_data import PATTERN_FONT_GAP as PATTERN_FONT_GAP
from .pattern_data import PATTERN_FONT_HEIGHT as PATTERN_FONT_HEIGHT
from .pattern_data import PATTERN_FONT_WIDTH as PATTERN_FONT_WIDTH
from .pattern_data import PATTERN_HEART_SPRITE as PATTERN_HEART_SPRITE
from .pattern_data import PATTERN_ICON_DUNGEON_SPRITES as PATTERN_ICON_DUNGEON_SPRITES
from .pattern_data import PATTERN_ICON_NATURE_SPRITES as PATTERN_ICON_NATURE_SPRITES
from .pattern_data import PATTERN_INVADER_SPRITES as PATTERN_INVADER_SPRITES
from .pattern_data import TETROMINOES as TETROMINOES

PROJECT_NAME = "github_pixel_artworks"

# Artwork grid and intensity levels ------------------------------------------

DAYS_PER_WEEK = 7
MAX_WEEKS = 52
"""Widest artwork: one year of the contribution graph."""

TOP_LEVEL = 4
"""Darkest of GitHub's four contribution shades; the GUI paints levels 1 to TOP_LEVEL."""

MAX_FILE_LEVEL = 9
"""Highest level a single character can encode (the digit 9)."""

EMPTY_COLOR = "#ebedf0"
LEVEL_COLORS = {1: "#9be9a8", 2: "#40c463", 3: "#30a14e", TOP_LEVEL: "#216e39"}
"""GitHub's contribution greens. Levels above TOP_LEVEL use the darkest one."""

# Artwork file characters ----------------------------------------------------

EMPTY_CHARS = frozenset(" .xX0")
LEVEL_ONE_CHARS = frozenset("*1")
LEVEL_FOUR_CHARS = frozenset("#hH")
DIGITS = "0123456789"
"""Any digit is its own level; 0 is empty."""

FILLED_PIXEL = "#"
EMPTY_PIXEL = "."
"""Characters of the text preview."""

DATA_FOLDER = Path("data")
"""Where example artworks live and where the GUI saves drawings."""

# Calendar --------------------------------------------------------------------

SUNDAY = 6
"""``date.weekday()`` value for Sunday; GitHub's weeks start on Sunday."""

DAYS_PER_YEAR = 365

MIN_YEAR = 2000
MAX_YEAR = 2100
"""Range of target years accepted by the CLI and the GUI."""

COMMIT_HOUR_UTC = 12
"""Hour of day (UTC) every pixel commit is dated at.

GitHub groups contributions by UTC day, so noon keeps each pixel on its
intended square whatever the committer's local timezone.
"""

# GitHub ----------------------------------------------------------------------

GITHUB_URL = "https://github.com/"
CONTRIBUTIONS_URL = GITHUB_URL + "users/{username}/contributions"
"""The public contribution calendar of ``username``."""
REPO_API_URL = "https://api.github.com/repos/{owner}/{repo}"
FETCH_TIMEOUT_SECONDS = 15

PROFILE_REPO_URL = GITHUB_URL + "{username}/{username}"
"""The profile README repository of ``username``, the recommended target."""

GITHUB_USER_CONFIG_KEY = "github.user"
"""Git setting checked first when detecting the user's GitHub username."""
GH_COMMAND = "gh"
"""GitHub CLI, asked for the signed-in login when installed (``gh api user``)."""
GH_TIMEOUT_SECONDS = 5
GIT_CONFIG_TIMEOUT_SECONDS = 5
IDENTITY_FIX_HINT = (
    'Set it once with: git config --global user.name "Your Name" and '
    "git config --global user.email <an email on your GitHub account>"
)
"""How to fix a missing git identity, shown before anything is cloned or committed."""
COMMIT_SEARCH_URL = "https://api.github.com/search/commits?q={query}"
"""GitHub's public commit search, asked unauthenticated for the login behind ``user.email``."""
COMMIT_SEARCH_QUERY = "author-email:{email}"
COMMIT_SEARCH_TIMEOUT_SECONDS = 5
API_HEADERS = {"Accept": "application/vnd.github+json", "User-Agent": "github_pixel_artworks"}
"""Sent with GitHub API requests; the API rejects requests without a User-Agent."""

GITHUB_REMOTE_PREFIXES = (
    "git@github.com:",
    "ssh://git@github.com/",
    GITHUB_URL,
    "http://github.com/",
)

USERNAME_RE = re.compile(r"[A-Za-z0-9](?:[A-Za-z0-9]|-(?=[A-Za-z0-9])){0,38}")
"""1 to 39 letters, digits or single inner hyphens.

Also decides whether ``git config user.name`` can be taken as a guess of the
login: it must match in full, so names with spaces never do.
"""

DAY_COUNT_RE = re.compile(r">\s*([\d,]+) contributions? on ")
"""Day tooltip text, e.g. ``12 contributions on May 2nd.`` (``No contributions`` is skipped)."""

NOREPLY_RE = re.compile(r"(?:\d+\+)?(?P<login>[^@+]+)@users\.noreply\.github\.com", re.IGNORECASE)
"""GitHub's no-reply commit address, ``ID+login@users.noreply.github.com`` or ``login@...``."""

# Target repository and art commits ------------------------------------------

TARGET_CLONE_DIR_NAME = "target_cloned_repo"
"""Folder at the tool's project root that a URL target is cloned into, as ``<this>/<repo>``.

The project root is found from the package location (see ``art_repo.tool_project_root``),
so the path does not depend on the working directory. The folder is gitignored.
"""

URL_SCHEMES = ("https://", "http://", "ssh://", "git://", "file://")
"""Targets starting with one of these are cloned rather than opened."""

TOOL_MARKER = Path("src") / "github_pixel_artworks" / "__init__.py"
"""A file only a checkout of this project has."""

ART_MESSAGE_PREFIX = "pixel art "
"""Start of every art commit message, which is also how earlier art is recognised."""

REF_UPDATE_MESSAGE = "github-pixel-artworks"
"""Reflog message when the branch moves to the new art commits."""

PROGRESS_EVERY = 10
"""Log a progress line every this many commits."""

ART_BRANCH_PREFIX = "artworks"
"""Year branches are named ``artworks-<year>``."""

YEAR_BRANCH_PLACEHOLDERS = (ART_BRANCH_PREFIX, "art", "dedicated-art")
"""``--art-branch`` values expanded to ``artworks-<year>`` when ``--year`` is given."""

# Pattern generators ----------------------------------------------------------

PATTERN_RANDOM = "random"
PATTERN_MIRROR = "mirror"
PATTERN_WAVE = "wave"
PATTERN_TETRIS = "tetris"
PATTERN_TEXT = "text"
PATTERN_SPACE_INVADERS = "space_invaders"
PATTERN_GAME_OF_LIFE = "game_of_life"
PATTERN_HEARTS = "hearts"
PATTERN_STRIPES = "stripes"
PATTERN_ICONS_DUNGEON = "icons_dungeon"
PATTERN_ICONS_NATURE = "icons_nature"
PATTERN_NAMES = (
    PATTERN_RANDOM,
    PATTERN_MIRROR,
    PATTERN_WAVE,
    PATTERN_TETRIS,
    PATTERN_TEXT,
    PATTERN_SPACE_INVADERS,
    PATTERN_GAME_OF_LIFE,
    PATTERN_HEARTS,
    PATTERN_STRIPES,
    PATTERN_ICONS_DUNGEON,
    PATTERN_ICONS_NATURE,
)
"""Themes offered by the CLI ``--pattern`` flag and the GUI pattern control."""

PATTERN_DEFAULT_WIDTH = 20
PATTERN_DEFAULT_DENSITY = 0.45
"""Share of cells filled by the random and mirror patterns."""
PATTERN_WAVE_PERIOD = 13
"""Week period of the sine wave pattern."""
PATTERN_TETRIS_MIN_HEIGHT = 1
PATTERN_TETRIS_TYPICAL_HEIGHT = 4
PATTERN_TETRIS_MAX_HEIGHT = 5
"""Grounded stack height, in rows from Saturday: mostly 1-4, occasionally one taller."""
PATTERN_TETRIS_DENSITY = 0.35
"""Default Tetris density: the share of columns that belong to a stack cluster (sparse)."""
PATTERN_TETRIS_CLUSTER_MIN = 3
PATTERN_TETRIS_CLUSTER_MAX = 7
"""Width in columns of one pile of pieces; gaps between piles come from density."""
PATTERN_INVADER_GAP = 5
"""Empty columns between Space Invader sprites."""
PATTERN_LIFE_GENERATIONS = 12
"""Conway generations to evolve the seeded soup before painting."""
PATTERN_LIFE_DENSITY = 0.32
"""Default fill chance of the Game of Life soup."""
PATTERN_HEART_GAP = 3
"""Empty columns between repeated 5-wide hearts."""
PATTERN_ICON_GAP = 3
"""Empty columns between stamped dungeon or nature icons."""
PATTERN_TEXT_ALIGN_CENTER = "center"
PATTERN_TEXT_ALIGN_LEFT = "left"
PATTERN_TEXT_ALIGNS = (PATTERN_TEXT_ALIGN_CENTER, PATTERN_TEXT_ALIGN_LEFT)
PATTERN_OVERFLOW_ERROR = "error"
PATTERN_OVERFLOW_TRUNCATE = "truncate"
PATTERN_OVERFLOWS = (PATTERN_OVERFLOW_ERROR, PATTERN_OVERFLOW_TRUNCATE)

# Font glyphs, tetrominoes and sprites are defined in pattern_data.py and
# re-exported from this module (see the import at the top).

# CLI exit codes --------------------------------------------------------------

EXIT_DRAWING_FAILED = 2
EXIT_BAD_ARTWORK = 4
EXIT_BAD_ARGUMENT = 5

# GUI -------------------------------------------------------------------------

CELL_SIZE = 24
"""Fallback cell size in pixels, used only before the canvas has a real width."""
MIN_CELL_SIZE = 12
MAX_CELL_SIZE = 80
GRID_BACKGROUND = "#f0f0f0"
CELL_OUTLINE = "#999"
CANVAS_BORDER = "#888"
DARK_LEVEL_TEXT_FROM = 3
"""Level from which the picker button label is white instead of black."""

DEFAULT_COLUMNS = MAX_WEEKS
"""New drawings and the editor's first grid: one year of weeks."""
MIN_COLUMNS = 3

WINDOW_SIZE = (1840, 600)
"""Preferred first size: as wide as a 1920x1080 screen allows after the margin.

A wider window makes Fit mode cells larger while a 52-week year still stays
on screen next to both side panes.
"""
WINDOW_SCREEN_MARGIN = 80
"""Pixels left free on each axis when the screen is smaller than WINDOW_SIZE."""
WINDOW_MIN_SIZE = (720, 400)

DRAWINGS_PANE_WIDTH = 210
DRAWINGS_PANE_MIN_WIDTH = 150
EDITOR_PANE_MIN_WIDTH = 200
"""The grid scrolls horizontally when it is wider than its pane."""
ACTIONS_PANE_WIDTH = 280
ACTIONS_PANE_MIN_WIDTH = 240
"""Side panes keep their width when the window is resized; the grid pane absorbs the change."""
PATTERN_BAR_PADX = 4
"""Horizontal padding on each side of a control in the pattern bar."""
DRAWING_BUTTON_WIDTH = 7
"""Characters; keeps Load, Delete and Refresh on one row of the drawings pane."""
HINT_PADDING = 24
"""Pixels; hints wrap at the actions pane width minus this."""
LOG_LINES = 4
"""Requested Log height in lines; the widget grows with the window."""
HINT_COLOR = "#555"
QUEUE_POLL_MS = 80
STATUS_READY = "Ready"
STATUS_HINT = (
    "Ready - draw on the grid, pick a year and the target repository, then Generate Commits."
)
GENERATE_BUTTON_TEXT = "Generate Commits"
"""Label of the button that adds the art commits, and of its confirmation dialogs."""

# Grid diagram (scripts/render_grid_diagram.py) -------------------------------

DIAGRAM_ARTWORK = DATA_FOLDER / "heart.txt"
DIAGRAM_OUTPUT = Path("images") / "grid_diagram.svg"
"""Relative to the project root."""
DIAGRAM_YEAR = 2026

DIAGRAM_CELL = 26
DIAGRAM_PITCH = DIAGRAM_CELL + 4
DIAGRAM_GRID_LEFT = 96
DIAGRAM_GRID_TOP = 104
DIAGRAM_LEGEND_GAP = 36
DIAGRAM_RIGHT_MARGIN = 300
DIAGRAM_BOTTOM_MARGIN = 60
DIAGRAM_MUTED = "#57606a"
DIAGRAM_DAY_NAMES = ("Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat")
DIAGRAM_LEGEND = (
    ("space . x 0", "no commits"),
    ("* 1", "1 x multiplier"),
    ("2", "2 x multiplier"),
    ("3", "3 x multiplier"),
    ("4 # H", "4 x multiplier"),
)
"""File characters and what they become."""


if __name__ == "__main__":
    print("Config")
    print(f"{PROJECT_NAME = }")
    print(f"{PATTERN_FONT = }")
    print(f"{PATTERN_FONT_GAP = }")
    print(f"{PATTERN_FONT_HEIGHT = }")
    print(f"{PATTERN_FONT_WIDTH = }")
    print(f"{PATTERN_HEART_SPRITE = }")
    print(f"{PATTERN_ICON_DUNGEON_SPRITES = }")
    print(f"{PATTERN_ICON_NATURE_SPRITES = }")
    print(f"{PATTERN_INVADER_SPRITES = }")
    print(f"{TETROMINOES = }")
    print(f"{DAYS_PER_WEEK = }")
    print(f"{MAX_WEEKS = }")
    print(f"{TOP_LEVEL = }")
    print(f"{MAX_FILE_LEVEL = }")
    print(f"{EMPTY_COLOR = }")
    print(f"{LEVEL_COLORS = }")
    print(f"{EMPTY_CHARS = }")
    print(f"{LEVEL_ONE_CHARS = }")
    print(f"{LEVEL_FOUR_CHARS = }")
    print(f"{DIGITS = }")
    print(f"{FILLED_PIXEL = }")
    print(f"{EMPTY_PIXEL = }")
    print(f"{DATA_FOLDER = }")
    print(f"{SUNDAY = }")
    print(f"{DAYS_PER_YEAR = }")
    print(f"{MIN_YEAR = }")
    print(f"{MAX_YEAR = }")
    print(f"{COMMIT_HOUR_UTC = }")
    print(f"{GITHUB_URL = }")
    print(f"{CONTRIBUTIONS_URL = }")
    print(f"{REPO_API_URL = }")
    print(f"{FETCH_TIMEOUT_SECONDS = }")
    print(f"{PROFILE_REPO_URL = }")
    print(f"{GITHUB_USER_CONFIG_KEY = }")
    print(f"{GH_COMMAND = }")
    print(f"{GH_TIMEOUT_SECONDS = }")
    print(f"{GIT_CONFIG_TIMEOUT_SECONDS = }")
    print(f"{IDENTITY_FIX_HINT = }")
    print(f"{COMMIT_SEARCH_URL = }")
    print(f"{COMMIT_SEARCH_QUERY = }")
    print(f"{COMMIT_SEARCH_TIMEOUT_SECONDS = }")
    print(f"{API_HEADERS = }")
    print(f"{GITHUB_REMOTE_PREFIXES = }")
    print(f"{USERNAME_RE = }")
    print(f"{DAY_COUNT_RE = }")
    print(f"{NOREPLY_RE = }")
    print(f"{TARGET_CLONE_DIR_NAME = }")
    print(f"{URL_SCHEMES = }")
    print(f"{TOOL_MARKER = }")
    print(f"{ART_MESSAGE_PREFIX = }")
    print(f"{REF_UPDATE_MESSAGE = }")
    print(f"{PROGRESS_EVERY = }")
    print(f"{ART_BRANCH_PREFIX = }")
    print(f"{YEAR_BRANCH_PLACEHOLDERS = }")
    print(f"{PATTERN_RANDOM = }")
    print(f"{PATTERN_MIRROR = }")
    print(f"{PATTERN_WAVE = }")
    print(f"{PATTERN_TETRIS = }")
    print(f"{PATTERN_TEXT = }")
    print(f"{PATTERN_SPACE_INVADERS = }")
    print(f"{PATTERN_GAME_OF_LIFE = }")
    print(f"{PATTERN_HEARTS = }")
    print(f"{PATTERN_STRIPES = }")
    print(f"{PATTERN_ICONS_DUNGEON = }")
    print(f"{PATTERN_ICONS_NATURE = }")
    print(f"{PATTERN_NAMES = }")
    print(f"{PATTERN_DEFAULT_WIDTH = }")
    print(f"{PATTERN_DEFAULT_DENSITY = }")
    print(f"{PATTERN_WAVE_PERIOD = }")
    print(f"{PATTERN_TETRIS_MIN_HEIGHT = }")
    print(f"{PATTERN_TETRIS_TYPICAL_HEIGHT = }")
    print(f"{PATTERN_TETRIS_MAX_HEIGHT = }")
    print(f"{PATTERN_TETRIS_DENSITY = }")
    print(f"{PATTERN_TETRIS_CLUSTER_MIN = }")
    print(f"{PATTERN_TETRIS_CLUSTER_MAX = }")
    print(f"{PATTERN_INVADER_GAP = }")
    print(f"{PATTERN_LIFE_GENERATIONS = }")
    print(f"{PATTERN_LIFE_DENSITY = }")
    print(f"{PATTERN_HEART_GAP = }")
    print(f"{PATTERN_ICON_GAP = }")
    print(f"{PATTERN_TEXT_ALIGN_CENTER = }")
    print(f"{PATTERN_TEXT_ALIGN_LEFT = }")
    print(f"{PATTERN_TEXT_ALIGNS = }")
    print(f"{PATTERN_OVERFLOW_ERROR = }")
    print(f"{PATTERN_OVERFLOW_TRUNCATE = }")
    print(f"{PATTERN_OVERFLOWS = }")
    print(f"{EXIT_DRAWING_FAILED = }")
    print(f"{EXIT_BAD_ARTWORK = }")
    print(f"{EXIT_BAD_ARGUMENT = }")
    print(f"{CELL_SIZE = }")
    print(f"{MIN_CELL_SIZE = }")
    print(f"{MAX_CELL_SIZE = }")
    print(f"{GRID_BACKGROUND = }")
    print(f"{CELL_OUTLINE = }")
    print(f"{CANVAS_BORDER = }")
    print(f"{DARK_LEVEL_TEXT_FROM = }")
    print(f"{DEFAULT_COLUMNS = }")
    print(f"{MIN_COLUMNS = }")
    print(f"{WINDOW_SIZE = }")
    print(f"{WINDOW_SCREEN_MARGIN = }")
    print(f"{WINDOW_MIN_SIZE = }")
    print(f"{DRAWINGS_PANE_WIDTH = }")
    print(f"{DRAWINGS_PANE_MIN_WIDTH = }")
    print(f"{EDITOR_PANE_MIN_WIDTH = }")
    print(f"{ACTIONS_PANE_WIDTH = }")
    print(f"{ACTIONS_PANE_MIN_WIDTH = }")
    print(f"{PATTERN_BAR_PADX = }")
    print(f"{DRAWING_BUTTON_WIDTH = }")
    print(f"{HINT_PADDING = }")
    print(f"{LOG_LINES = }")
    print(f"{HINT_COLOR = }")
    print(f"{QUEUE_POLL_MS = }")
    print(f"{STATUS_READY = }")
    print(f"{STATUS_HINT = }")
    print(f"{GENERATE_BUTTON_TEXT = }")
    print(f"{DIAGRAM_ARTWORK = }")
    print(f"{DIAGRAM_OUTPUT = }")
    print(f"{DIAGRAM_YEAR = }")
    print(f"{DIAGRAM_CELL = }")
    print(f"{DIAGRAM_PITCH = }")
    print(f"{DIAGRAM_GRID_LEFT = }")
    print(f"{DIAGRAM_GRID_TOP = }")
    print(f"{DIAGRAM_LEGEND_GAP = }")
    print(f"{DIAGRAM_RIGHT_MARGIN = }")
    print(f"{DIAGRAM_BOTTOM_MARGIN = }")
    print(f"{DIAGRAM_MUTED = }")
    print(f"{DIAGRAM_DAY_NAMES = }")
    print(f"{DIAGRAM_LEGEND = }")
else:
    pass
