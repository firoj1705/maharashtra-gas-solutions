"""
Single source of truth for Maharashtra Gas Solutions company details,
partners, solutions, advantages, executed projects, and services.
Templates read these through core.context_processors.
"""

COMPANY = {
    "name": "Maharashtra Gas Solutions",
    "name_marathi": "महाराष्ट्र गॅस सोल्यूशन्स",
    "short_name": "MGS",
    "estd": "2021",
    "tagline": "Flammable Gas Handling & Storage Systems",
    "subtagline": "LPG & PNG Pipeline Installation • LPG Gas Banks • PNGRB Certified",
    "about_short": (
        "Gas systems and pipeline installation services provider based in Pune, "
        "Maharashtra, offering LPG pipeline installation, LPG gas banks, and PNG "
        "(Piped Natural Gas) pipeline installations for commercial & industrial clients."
    ),
    "gstin": "27AITPT3083H1ZL",
    "udyam": "MH-26-077 3819",
    "shop_act": "1109 5939 240",
    "phone_display": "+91-9763 98 1778",
    "phone_link": "+919763981778",
    "phone_secondary_display": "+91-9075 47 7067",
    "phone_secondary_link": "+919075477067",
    "whatsapp_link": "919763981778",
    "email": "mahagas.solutions@gmail.com",
    "office_address": (
        "Sr No 127/6/2, Oxford Paradise, D-702, Vidhya Valley School Rd, SUS, Pune 411 021"
    ),
    "office_city": "Pune",
    "office_map_url": (
        "https://www.google.com/maps/search/?api=1&query="
        "Oxford+Paradise%2C+Vidhya+Valley+School+Rd%2C+Sus%2C+Pune+411021"
    ),
    "office_map_embed": (
        "https://maps.google.com/maps?q="
        "Oxford+Paradise,+Vidhya+Valley+School+Rd,+Sus,+Pune+411021"
        "&t=&z=15&ie=UTF8&iwloc=&output=embed"
    ),
    "works_address": (
        "Kranti Fabricators, Near Ashta Liners, Islampur Road, Sangli 416 301"
    ),
    "works_city": "Sangli",
    "works_map_url": (
        "https://www.google.com/maps/search/?api=1&query="
        "Ashta+Liners+Pvt+Ltd%2C+Sangli-Islampur+Road%2C+Ashta%2C+Sangli+416301"
    ),
    "works_map_embed": (
        "https://maps.google.com/maps?q="
        "Ashta+Liners+Pvt+Ltd,+Sangli-Islampur+Road,+Ashta,+Sangli+416301"
        "&t=&z=15&ie=UTF8&iwloc=&output=embed"
    ),
    "gases": ["CH₄", "C₃H₈", "C₄H₁₀"],
}

# Gas company partners & joint IP vendorship
PARTNERS = [
    {
        "name": "HPOIL GAS",
        "role": "Joint IP Vendorship — CGD Kolhapur",
        "badge": "CGD Partner",
        "tag": "PNG",
    },
    {
        "name": "Bharat Petroleum (BPCL)",
        "role": "Joint IP Vendorship — CGD Sangli",
        "badge": "CGD Partner",
        "tag": "PNG & LPG",
    },
    {
        "name": "SUPERGAS",
        "role": "Commercial & Industrial LPG Brand Partner",
        "badge": "Energy Partner",
        "tag": "LPG",
    },
]

# Core solutions highlighted for commercial & industrial clients
SOLUTIONS = [
    {
        "icon": "🔄",
        "title": "Fuel Conversion Solution",
        "text": "Conversion of conventional fuels to clean, efficient LPG or PNG firing systems.",
    },
    {
        "icon": "⚙️",
        "title": "Second Stage Gas Train",
        "text": "Engineered second-stage regulating gas trains with safety shut-off and calibrated gauges.",
    },
    {
        "icon": "📜",
        "title": "Internal Pipeline (PNGRB Certified)",
        "text": "Internal gas pipelines executed with complete certification as per PNGRB guidelines.",
    },
    {
        "icon": "✅",
        "title": "Third Party Inspection (PNGRB)",
        "text": "Third party inspection and documentation carried out under PNGRB guidelines.",
    },
    {
        "icon": "🛢️",
        "title": "Gas Storage & Systems (IS 6044)",
        "text": "LPG cylinder banks, manifolds and gas storage systems designed as per IS 6044.",
    },
]

# Key technical advantages
ADVANTAGES = [
    {"icon": "👨‍🏭", "title": "WPS / PQR Welder", "text": "Qualified welding procedures and certified welders for leak-free joints."},
    {"icon": "🧱", "title": "Jindal Pipe Inventory", "text": "Ready stock of genuine Jindal pipes for fast mobilization and delivery."},
    {"icon": "🔩", "title": "Certified Pipe Fittings", "text": "Approved valves, flanges and fittings sourced with test certificates."},
    {"icon": "🧭", "title": "Calibrated Gauges & Systems", "text": "Accurate, calibrated pressure gauges and testing instruments on every site."},
    {"icon": "🧪", "title": "Authorised Leak Testing Tie-up", "text": "Tie-up with an authorised leak testing agency for certified soundness reports."},
]

# Products & services with detailed scope
SERVICES = [
    {
        "slug": "fuel-conversion-solutions",
        "title": "Fuel Conversion Solutions",
        "icon": "🔄",
        "photo": "img/projects/second-stage-gas-train.jpg",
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
        "slug": "second-stage-gas-train",
        "title": "Second Stage Gas Train & Regulating Stations",
        "icon": "⚙️",
        "photo": "img/projects/pressure-regulating-station.jpg",
        "summary": (
            "High and low pressure regulating stations and second-stage gas trains "
            "with slam-shut protection, relief, filtration and calibrated gauges."
        ),
        "points": [
            "Single and two-stage regulating skids",
            "Slam-shut valves, creep relief and strainers",
            "Calibrated pressure gauges and isolation valves",
            "Set-point tuning and performance records",
        ],
    },
    {
        "slug": "png-pipeline",
        "title": "Internal & External PNG Pipeline (PNGRB Certified)",
        "icon": "🧯",
        "photo": "img/projects/gas-train-closeup.jpg",
        "summary": (
            "Piped Natural Gas (PNG) distribution piping from city gas tap-off to "
            "burner point, with certification as per PNGRB guidelines."
        ),
        "points": [
            "Joint IP vendorship support with HPOIL Gas & BPCL CGD",
            "MDPE and Jindal MS above / below ground piping",
            "Service regulators and burner-point isolation",
            "Certification as per PNGRB guidelines & as-built handover",
        ],
    },
    {
        "slug": "tpi-certification-pngrb",
        "title": "Third Party Inspection under PNGRB Guidelines",
        "icon": "✅",
        "photo": "img/projects/supergas-partner-station.jpg",
        "summary": (
            "Third Party Inspection and certification of gas installations under "
            "PNGRB guidelines, with a complete test and inspection dossier."
        ),
        "points": [
            "Stage-wise inspection of material and WPS/PQR welding",
            "Witness of pressure and authorised leak testing",
            "Compliance review against PNGRB / IS 6044 codes",
            "TPI certificate and inspection report",
        ],
    },
    {
        "slug": "off-take-manifold-is-6044",
        "title": "Gas Storage, Banks & Off-Take Manifolds (IS 6044)",
        "icon": "🛠️",
        "photo": "img/projects/lpg-station-hero.jpg",
        "summary": (
            "Vapour and liquid off-take manifolds and LPG gas banks for commercial "
            "and industrial clients, designed and installed as per IS 6044."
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
        "title": "Liquefied Petroleum Gas (LPG) Pipeline",
        "icon": "🔥",
        "photo": "img/projects/gas-manifold-header.jpg",
        "summary": (
            "Turnkey LPG pipeline networks for industrial, commercial and "
            "institutional kitchens — supply, fabrication, testing and commissioning."
        ),
        "points": [
            "Jindal MS seamless / ERW and copper pipeline networks",
            "WPS/PQR welding and pneumatic pressure testing",
            "Certified valves, filters, fittings and metering",
            "Authorised leak and soundness test records",
        ],
    },
    {
        "slug": "lpg-vaporization-unit",
        "title": "LPG Vaporization Unit",
        "icon": "♨️",
        "photo": "img/projects/vaporizer-unit.jpg",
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
        "slug": "application-engineering-piping-design",
        "title": "Application Engineering and Piping Design",
        "icon": "📐",
        "photo": "img/projects/lpg-station-exterior.jpg",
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
        "slug": "gas-leak-detection-system",
        "title": "Gas Leak Detection System",
        "icon": "🚨",
        "photo": "img/projects/gas-manifold-header.jpg",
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
]

SERVICES_BY_SLUG = {service["slug"]: service for service in SERVICES}

# Executed projects in Western Maharashtra, segregated gas-wise.
EXECUTED_PROJECTS = [
    {
        "gas": "PNG",
        "full_name": "Piped Natural Gas (PNG) Pipelines",
        "badge_class": "badge--png",
        "icon": "🧯",
        "projects": [
            {
                "client": "Arogyam Waste Management",
                "location": "Kagal, Kolhapur",
                "scope": "300 feet PNG pipeline",
            },
            {
                "client": "SB Resheller Pvt Ltd",
                "location": "Shiroli, Kolhapur",
                "scope": "100 feet PNG pipeline",
            },
            {
                "client": "Kolhapur Foundry Cluster Unit I",
                "location": "Shiroli, Kolhapur",
                "scope": "20 feet PNG pipeline",
            },
            {
                "client": "Kolhapur Foundry Cluster Unit II",
                "location": "Gokul Shirgaon, Kolhapur",
                "scope": "20 feet PNG pipeline",
            },
            {
                "client": "Niyaaz Biryani Restaurant",
                "location": "Kolhapur",
                "scope": "45 feet PNG pipeline",
            },
        ],
    },
    {
        "gas": "LPG",
        "full_name": "LPG Gas Banks & Industrial Installations",
        "badge_class": "badge--lpg",
        "icon": "🔥",
        "projects": [
            {
                "client": "Ground Up EcoWaste",
                "location": "Kolhapur",
                "scope": "LPG Gas Bank",
            },
            {
                "client": "Ground Up EcoWaste Private Limited",
                "location": "Nandani, Kolhapur",
                "scope": "LPG Gas System",
            },
            {
                "client": "VAREX Manufacturing Private Limited",
                "location": "Pune",
                "scope": "LPG Gas System",
            },
            {
                "client": "Systherm Engineering Private Limited",
                "location": "Jaysingpur, Kolhapur",
                "scope": "LPG Gas System",
            },
        ],
    },
    {
        "gas": "Aerosol Butane",
        "full_name": "Aerosol Butane Gas Bank",
        "badge_class": "badge--butane",
        "icon": "🧪",
        "projects": [
            {
                "client": "Eminent Animes",
                "location": "Kolhapur",
                "scope": "Aerosol Butane Gas Bank",
            },
        ],
    },
]

# Real site photographs from executed installations
GALLERY = [
    {
        "src": "img/projects/lpg-station-hero.jpg",
        "title": "LPG Gas Bank & Station Manifold",
        "caption": "Complete manifold setup with safety signage and vaporizer piping.",
    },
    {
        "src": "img/projects/gas-manifold-header.jpg",
        "title": "Industrial Manifold Header",
        "caption": "Fabricated header with isolation valves, strainer and calibrated line fittings.",
    },
    {
        "src": "img/projects/vaporizer-unit.jpg",
        "title": "LPG Vaporization Unit",
        "caption": "High-capacity vaporizer installation with industrial pipeline distribution.",
    },
    {
        "src": "img/projects/second-stage-gas-train.jpg",
        "title": "Second Stage Gas Train",
        "caption": "Yellow LPG line with pressure regulator, strainer and calibrated gauges.",
    },
    {
        "src": "img/projects/pressure-regulating-station.jpg",
        "title": "Dual-Line Pressure Regulating Station",
        "caption": "Redundant regulating skid with shut-off valves and pressure monitoring.",
    },
    {
        "src": "img/projects/supergas-partner-station.jpg",
        "title": "SUPERGAS Energy Partner Site",
        "caption": "Safety-compliant LPG installation with statutory signage boards.",
    },
    {
        "src": "img/projects/gas-train-closeup.jpg",
        "title": "Calibrated Gauge & Valve Assembly",
        "caption": "Precision-fitted pressure gauge, filter and isolation valve on burner line.",
    },
    {
        "src": "img/projects/lpg-station-exterior.jpg",
        "title": "Completed Gas Station Shed",
        "caption": "Ventilated industrial gas bank enclosure built to safety norms.",
    },
]

# Sectors served
SECTORS = [
    {"icon": "🏭", "name": "Manufacturing & Process Plants"},
    {"icon": "🏨", "name": "Hotels, Resorts & Central Kitchens"},
    {"icon": "🏥", "name": "Hospitals & Institutions"},
    {"icon": "🍽️", "name": "Food Processing & Bakeries"},
    {"icon": "🏢", "name": "Residential & Commercial Complexes"},
    {"icon": "🔬", "name": "Laboratories & R&D Facilities"},
]

# Strengths — exact points from business profile
STRENGTHS = [
    {
        "icon": "⚡",
        "title": "Faster Response",
        "text": "Faster response to customer requirements from enquiry to site mobilization.",
    },
    {
        "icon": "🔄",
        "title": "Flexible Project Execution",
        "text": "Adaptable scheduling and execution tailored to your plant shutdowns and site needs.",
    },
    {
        "icon": "💰",
        "title": "Competitive Costs",
        "text": "Competitive labour and fabrication costs backed by our own Sangli works.",
    },
    {
        "icon": "🤝",
        "title": "Direct Owner Communication",
        "text": "Direct communication with the business owner for quick decisions and accountability.",
    },
    {
        "icon": "🎯",
        "title": "Small & Large Projects Welcome",
        "text": "Willingness to handle smaller projects that larger contractors may not prioritize.",
    },
    {
        "icon": "📋",
        "title": "Strict Indian Standards Compliance",
        "text": "Strictly follow Indian Standards guidelines (IS 6044, PNGRB) with full documentation.",
    },
]

# Delivery process shown on the services page
PROCESS = [
    {"step": "01", "title": "Site survey", "text": "Visit, measure and record existing utilities and gas demand."},
    {"step": "02", "title": "Engineering", "text": "Load calculation, line sizing, drawings and a priced scope."},
    {"step": "03", "title": "Fabrication", "text": "Manifolds, skids and spools built at our Sangli works."},
    {"step": "04", "title": "Erection", "text": "Piping, supports, regulators and detection wired up on site."},
    {"step": "05", "title": "Testing", "text": "Pressure, soundness and authorised leak tests with records."},
    {"step": "06", "title": "Handover", "text": "Commissioning, operator training, as-built and TPI dossier."},
]
