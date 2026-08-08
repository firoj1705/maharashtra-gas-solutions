"""
Single source of truth for the company details printed on the MGS visiting card
and services leaflet. Templates read these through core.context_processors.
"""

COMPANY = {
    "name": "Maharashtra Gas Solutions",
    "name_marathi": "महाराष्ट्र गॅस सोल्यूशन्स",
    "short_name": "MGS",
    "tagline": "EPC - Gas Storage & Pipeline Services",
    "gstin": "27AITPT3083H1ZL",
    "udyam": "UDYAM-MH-26-0773819",
    "contact_person": "Tanekhan Himmat",
    "phone_display": "+91-9763 98 1778",
    "phone_link": "+919763981778",
    "whatsapp_link": "919763981778",
    "email": "mahagas.solutions@gmail.com",
    "office_address": (
        "Sr No 127/6/2, OPD-702, Vidhya Valley School Rd, SUS, Pune 411 021"
    ),
    "office_city": "Pune",
    "works_address": (
        "Kranti Fabricators, Nr Ashta Liners, Islampur Road, Sangli 416 301"
    ),
    "works_city": "Sangli",
    "gases": ["CH₄", "C₃H₈", "C₄H₁₀"],
}

# Products & services exactly as listed on the leaflet, with a short blurb and
# an icon glyph for the cards on the site.
SERVICES = [
    {
        "slug": "application-engineering-piping-design",
        "title": "Application Engineering and Piping Design",
        "icon": "📐",
        "summary": (
            "End-to-end application engineering — load calculations, line sizing, "
            "P&IDs, isometrics and layout drawings for gas installations."
        ),
        "points": [
            "Heat load and gas consumption study",
            "Pipe sizing, pressure drop and material take-off",
            "P&ID, isometric and GA drawings",
            "Statutory drawing support for approvals",
        ],
    },
    {
        "slug": "off-take-manifold-is-6044",
        "title": "Gas Vapour / Liquid Off Take Manifold Set Up (IS 6044)",
        "icon": "🛠️",
        "summary": (
            "Vapour and liquid off-take manifolds for commercial cylinder banks, "
            "designed and installed to IS 6044."
        ),
        "points": [
            "Vapour off-take and liquid off-take manifold banks",
            "Cylinder bank layout as per IS 6044",
            "Change-over assemblies and safety relief",
            "Manifold room ventilation and safety fittings",
        ],
    },
    {
        "slug": "lpg-pipeline",
        "title": "Liquified Petroleum Gas (LPG) Pipeline",
        "icon": "🔥",
        "summary": (
            "Turnkey LPG pipeline networks for industrial, commercial and "
            "institutional kitchens — supply, fabrication, testing and commissioning."
        ),
        "points": [
            "Seamless / ERW MS and copper pipeline networks",
            "Welding, radiography and pneumatic pressure testing",
            "Isolation valves, filters and metering",
            "Commissioning with leak and soundness test records",
        ],
    },
    {
        "slug": "png-pipeline",
        "title": "Piped Natural Gas (PNG) Pipeline",
        "icon": "🧯",
        "summary": (
            "PNG distribution piping from the city gas network tap-off to each "
            "burner point, executed to PNGRB and OISD practice."
        ),
        "points": [
            "Tap-off coordination with the city gas distributor",
            "MDPE and MS above / below ground piping",
            "Service regulators and burner-point isolation",
            "As-built documentation and handover",
        ],
    },
    {
        "slug": "lpg-vaporization-unit",
        "title": "LPG Vaporization Unit",
        "icon": "♨️",
        "summary": (
            "Electric and water-bath LPG vaporizers sized to your peak draw-off, "
            "with skid piping, controls and safety interlocks."
        ),
        "points": [
            "Capacity selection against peak vapour demand",
            "Vaporizer skid with pumps and control panel",
            "Level, temperature and pressure interlocks",
            "Installation, commissioning and operator training",
        ],
    },
    {
        "slug": "gas-pressure-regulating-station",
        "title": "High & Low Gas Pressure Regulating Station",
        "icon": "⚙️",
        "summary": (
            "First and second stage pressure regulating stations with slam-shut "
            "protection, relief and filtration for stable delivery pressure."
        ),
        "points": [
            "Single and two-stage regulating skids",
            "Slam-shut valves and creep relief",
            "Filters, strainers and pressure gauges",
            "Set-point tuning and performance records",
        ],
    },
    {
        "slug": "fuel-conversion-solutions",
        "title": "Fuel Conversion Solutions",
        "icon": "🔄",
        "summary": (
            "Conversion of furnace oil, diesel, coal and wood-fired equipment to "
            "clean LPG or natural gas firing, with burner retrofits."
        ),
        "points": [
            "Feasibility and fuel-cost saving study",
            "Burner selection and retrofit engineering",
            "Boiler, oven, furnace and dryer conversions",
            "Pre and post conversion efficiency comparison",
        ],
    },
    {
        "slug": "gas-leak-detection-system",
        "title": "Gas Leak Detection System",
        "icon": "🚨",
        "summary": (
            "Fixed gas detection with addressable controllers, sounders and "
            "auto shut-off valves wired for fail-safe operation."
        ),
        "points": [
            "LPG / natural gas / CO detector layout",
            "Controllers with audio-visual alarms",
            "Interlocked solenoid auto shut-off valves",
            "Calibration and annual maintenance support",
        ],
    },
    {
        "slug": "tpi-certification-pngrb",
        "title": "TPI Certification as per PNGRB Standards",
        "icon": "✅",
        "summary": (
            "Third Party Inspection and certification of gas installations against "
            "PNGRB standards, with a complete test and inspection dossier."
        ),
        "points": [
            "Stage-wise inspection of material and welding",
            "Witness of pressure and leak testing",
            "Compliance review against PNGRB / IS codes",
            "TPI certificate and inspection report",
        ],
    },
]

SERVICES_BY_SLUG = {service["slug"]: service for service in SERVICES}

# Sectors served — used on the home page.
SECTORS = [
    {"icon": "🏭", "name": "Manufacturing & Process Plants"},
    {"icon": "🏨", "name": "Hotels, Resorts & Central Kitchens"},
    {"icon": "🏥", "name": "Hospitals & Institutions"},
    {"icon": "🍽️", "name": "Food Processing & Bakeries"},
    {"icon": "🏢", "name": "Residential & Commercial Complexes"},
    {"icon": "🔬", "name": "Laboratories & R&D Facilities"},
]

# Why-us blocks on the home page.
STRENGTHS = [
    {
        "icon": "📋",
        "title": "Code-compliant by default",
        "text": (
            "Every installation is engineered to IS 6044, PNGRB and OISD practice, "
            "with the test records to prove it."
        ),
    },
    {
        "icon": "🔧",
        "title": "Single-window EPC",
        "text": (
            "Design, supply, fabrication, erection, testing and commissioning "
            "handled by one accountable team."
        ),
    },
    {
        "icon": "🏗️",
        "title": "Own fabrication works",
        "text": (
            "Manifolds and skids are fabricated at our Sangli works, so quality and "
            "schedule stay under our control."
        ),
    },
    {
        "icon": "🛡️",
        "title": "Safety-first execution",
        "text": (
            "Hot-work permits, trained welders, calibrated gauges and documented "
            "leak testing on every job."
        ),
    },
]

# Indicative delivery process shown on the services page.
PROCESS = [
    {"step": "01", "title": "Site survey", "text": "Visit, measure and record existing utilities and gas demand."},
    {"step": "02", "title": "Engineering", "text": "Load calculation, line sizing, drawings and a priced scope."},
    {"step": "03", "title": "Fabrication", "text": "Manifolds, skids and spools built at our Sangli works."},
    {"step": "04", "title": "Erection", "text": "Piping, supports, regulators and detection wired up on site."},
    {"step": "05", "title": "Testing", "text": "Pressure, soundness and leak tests with documented results."},
    {"step": "06", "title": "Handover", "text": "Commissioning, operator training, as-built and TPI dossier."},
]
