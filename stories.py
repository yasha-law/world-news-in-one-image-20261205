# stories.py — the 36 verified stories of Saturday 5 December 2026 (UTC).
#
# Every story happened or was first reported on 5 December 2026 (UTC).
# Sources and links are recorded in
# ~/workspace/goals/make-fun/hidden_files/news-1205-grok.md
# Collection cutoff: ~06:00 UTC on 5 December 2026.

DATE_LINE = "SATURDAY 5 DECEMBER 2026"
EDITION = "THE WORLD LEDGER"
TAGLINE = "36 stories from one day, checked against the wire"

REGIONS = ["Asia", "Europe", "Middle East", "North America", "Latin America", "Africa", "Oceania"]

REGION_COLORS = {
    "Asia": "#b3541e",
    "Europe": "#2f5d8a",
    "Middle East": "#7a4a8a",
    "North America": "#2e7d4f",
    "Latin America": "#a68a00",
    "Africa": "#8a5a2e",
    "Oceania": "#2e7d7d",
}

# Six numbers for the top strip: (big figure, caption).
TOP_NUMBERS = [
    ("22", "DEAD IN CHINA TUNNEL FIRE"),
    ("62", "KILLED IN PAPUA UNREST"),
    ("5", "KILLED AT SAROV NUCLEAR SITE"),
    ("6 MO", "BOLTON SENTENCED"),
    ("200+", "HUANG 'DON'T RECALL'"),
    ("19:00", "HASAN EXECUTION, GMT"),
]

# Headliners: (number, title, standfirst, body lines, art kind, region, lat, lon, outlet)
HEADLINERS = [
    (
        1,
        "HOSTAGES AT THE COPPER MINE",
        "Militants storm Barrick's Reko Diq camp in Pakistan",
        [
            "Gunmen hit the camp at dawn on Saturday,",
            "seizing several hostages, including",
            "foreign nationals. Troops moved in to",
            "free them; the Baloch Liberation Front",
            "claimed the attack and said it held",
            "about 20 foreign engineers.",
        ],
        "mine",
        "Asia", 29.0, 62.0, "Al Jazeera",
    ),
    (
        2,
        "COURT CLEARS FIRING SQUAD",
        "Supreme Court will not halt Hasan execution",
        [
            "The US Supreme Court refused on Friday",
            "to stop the execution of Nidal Hasan,",
            "who killed 13 at Fort Hood in 2009.",
            "He faces a firing squad at 1 p.m. CST",
            "on Saturday, the Army's first",
            "execution in 65 years.",
        ],
        "scales",
        "North America", 31.1, -97.8, "AP",
    ),
    (
        3,
        "JET DOWN OVER HORMUZ",
        "F-16 crashes; pilot rescued by drone boat",
        [
            "A US F-16 went down near the Strait of",
            "Hormuz on Friday. Its pilot ejected",
            "and was pulled from the sea by an",
            "uncrewed boat. Trump said the pilot",
            "was safe; whether enemy fire or a",
            "fault brought it down is unknown.",
        ],
        "jet",
        "Middle East", 26.5, 56.5, "AP",
    ),
]

# Briefs: (number, title, summary, region, lat, lon, outlet)
BRIEFS = [
    (
        4,
        "Bolton jailed for six months",
        "Ex-national security adviser sentenced for sharing diary entries of high-level briefings with family.",
        "North America", 39.0, -76.9, "BBC",
    ),
    (
        5,
        "Huang 'does not recall', 200 times",
        "Nvidia chief's closed-door testimony transcript shows the phrase again and again on China chips.",
        "North America", 38.9, -77.0, "AP",
    ),
    (
        6,
        "Tunnel fire kills 22 in China",
        "Truck blaze in a Fujian tunnel trapped 26 people late Friday; four were taken to hospital.",
        "Asia", 26.7, 119.5, "AP",
    ),
    (
        7,
        "Blast kills 5 at Russian nuclear site",
        "Accident at the Sarov research centre in central Russia; officials gave no cause.",
        "Europe", 54.9, 43.3, "BBC",
    ),
    (
        8,
        "62 killed in Papua unrest",
        "Police say a week of violence across Indonesia's Papua region left 62 dead, mostly civilians.",
        "Asia", -4.0, 138.0, "BBC",
    ),
    (
        9,
        "Houthis hit Riyadh a third night",
        "Saudi-led coalition says it intercepted a ballistic missile and a drone aimed at the capital.",
        "Middle East", 24.7, 46.7, "Al Jazeera",
    ),
    (
        10,
        "Trump pardons Billie Holiday",
        "Posthumous pardon for the jazz singer's drug conviction, nearly 80 years on.",
        "North America", 38.9, -77.0, "BBC",
    ),
    (
        11,
        "Forest renamed for John Wayne",
        "Trump signs order renaming a California national forest and a peak for the actor.",
        "North America", 34.1, -117.3, "AP",
    ),
    (
        12,
        "Duterte verdict date set: Dec 17",
        "After the defence rested, the Senate court set voting for 17 December; closing arguments on the 16th.",
        "Asia", 14.6, 121.0, "Philstar",
    ),
    (
        13,
        "Abby Choi murder verdict in",
        "Hong Kong court convicts her ex-husband and his family over the 2023 killing.",
        "Asia", 22.3, 114.2, "BBC",
    ),
]

# List items: (number, title, detail, region, lat, lon)
LIST = [
    (14, "Israel shells southern Syria", "Mortar and artillery fire in Deraa and Quneitra", "Middle East", 33.1, 35.8),
    (15, "Yemen jets strike Taiz 16 times", "Government warplanes hit Houthi positions", "Middle East", 13.6, 44.0),
    (16, "Duckworth: cut Iran war funds", "Senator cites F-16 crash in call to Congress", "North America", 38.9, -77.0),
    (17, "Cuba condemns leaflet drop", "Plane scattered anti-government leaflets over Havana", "Latin America", 23.1, -82.4),
    (18, "Judge voids refugee detention rule", "Policy could have detained tens of thousands", "North America", 38.9, -77.0),
    (19, "ICE officer shoots man in Texas", "Man hospitalised after San Antonio traffic stop", "North America", 29.4, -98.5),
    (20, "4 deputies shot near Houston", "Suspect dead after standoff inside a home", "North America", 29.8, -95.4),
    (21, "Buffett buried in small ceremony", "Son Howard: only his three children attended", "North America", 41.3, -96.0),
    (22, "Hawks 107, 76ers 98 in NBA Cup", "Wiggins scores all 18 in the fourth quarter", "North America", 33.7, -84.4),
    (23, "Spurs 129, Mavericks 122", "San Antonio reach the NBA Cup semi-finals", "North America", 32.8, -96.8),
    (24, "129 in Congress will not return", "110 House members and 19 senators to leave", "North America", 38.9, -77.0),
    (25, "Kennedy Center closure allowed", "Judge clears two-year, $250m renovation", "North America", 38.9, -77.0),
    (26, "Trump: US 'waiting' on Iran", "Says blockade cost Tehran $30bn in oil revenue", "North America", 38.9, -77.0),
    (27, "Court to hear parental-rights case", "Supreme Court takes Washington state dispute", "North America", 47.6, -122.3),
    (28, "Call to delay hemp ban a year", "Sen. Paul and Rep. Comer press Trump", "North America", 38.9, -77.0),
    (29, "US women lose to Jamaica", "Hayes defends side after 1-0 semi-final defeat", "Latin America", 18.0, -76.8),
    (30, "UK and France deny fake call", "Dismiss purported Burnham-Macron talk on Ukraine", "Europe", 51.5, -0.1),
    (31, "Botswana Star diamond to tour", "Gem goes on world tour before being cut up", "Africa", -22.0, 24.0),
    (32, "Niemann leads Australian Open", "Chilean 13 under in round three at Kingston Heath", "Oceania", -37.9, 145.0),
    (33, "Delhi air 'too toxic' for children", "Families limit a three-year-old's time outside", "Asia", 28.6, 77.2),
    (34, "Mayor Campbell quits Reform UK", "Luke Campbell becomes an independent", "Europe", 53.7, -0.3),
    (35, "F1 finale qualifying today", "Abu Dhabi grid set at 18:00 local; Norris fastest Friday", "Middle East", 24.5, 54.4),
    (36, "South Africa counts the cost", "Voters wanted change; ANC coalition talks go on", "Africa", -26.2, 28.0),
]

# UTC timeline: (time, short label). All times 5 December 2026, UTC.
TIMELINE = [
    ("00:11", "F-16 down"),
    ("00:31", "Huang transcript"),
    ("01:03", "Hasan ruling"),
    ("01:30", "Fake call denied"),
    ("02:39", "Tunnel fire reported"),
    ("03:10", "Reko Diq reported"),
    ("03:52", "Bolton sentenced"),
    ("05:35", "Holiday pardoned"),
]

# Stories we checked and left out, with the reason.
DATE_CHECK = [
    "US jobs: -6,000 in Nov — 4 Dec, 22:41 UTC",
    "FTSE 100 record 11,000 — 4 Dec",
    "Lagarde named WEF chair — 4 Dec",
    "Wall St 23/5 trading — first reported 4 Dec",
    "ICC: Alston testimony ended — 4 Dec",
    "Duterte ICC trial day 5 — 3–4 Dec",
    "Bitcoin two-year low $52,358 — 4 Dec",
]

FOOTER_SOURCES = "AP · Reuters · BBC · Al Jazeera · Philstar · Manila Times · Inquirer"
FOOTER_NOTE = (
    "Every story above happened or was first reported on 5 December 2026 (UTC). "
    "Nothing here is from an earlier day. Compiled from the outlets named."
)

ALL_STORIES = []
for _n, _t, _s, _b, _a, _r, _la, _lo, _o in HEADLINERS:
    ALL_STORIES.append((_n, _t, _r, _la, _lo))
for _n, _t, _s, _r, _la, _lo, _o in BRIEFS:
    ALL_STORIES.append((_n, _t, _r, _la, _lo))
for _n, _t, _d, _r, _la, _lo in LIST:
    ALL_STORIES.append((_n, _t, _r, _la, _lo))
ALL_STORIES.sort(key=lambda s: s[0])
