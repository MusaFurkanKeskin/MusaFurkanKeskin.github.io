"""All editable website content except publications (see pubs.json).

Weekly updates: add talks at the TOP of TALKS (the home page shows the latest ones), papers and preprints to
extra_pubs.json until they are in the CV (pubs.json is generated from the CV), then run build.py.
Sources: CV.pdf, CV_scattered_activities_supporting_document.pdf, Chalmers profile page (Dec. 2026).
"""

UPDATED = "27 December 2026"
BASE_URL = "https://musafurkankeskin.github.io"

PROFILE = {
    "name": "Musa Furkan Keskin",
    "short": "Furkan Keskin",
    "title": "Senior Researcher",
    "unit": "Communication Systems group, Department of Electrical Engineering",
    "org": "Chalmers University of Technology, Gothenburg, Sweden",
    "email": "furkan@chalmers.se",
    "photo": "assets/img/furkan.jpg",
}

LINKS = [  # (label, url, icon key), in display order
    ("Google Scholar", "https://scholar.google.com/citations?user=H_MajT0AAAAJ&hl=en", "scholar"),
    ("LinkedIn", "https://www.linkedin.com/in/musa-furkan-keskin", "linkedin"),
    ("Chalmers Profile", "https://www.chalmers.se/en/persons/furkan/", "chalmers"),
    ("Email", "mailto:furkan@chalmers.se", "mail"),
    ("ORCID", "https://orcid.org/0000-0002-7718-8377", "orcid"),
]
SCHOLAR = LINKS[0][1]
CS_GROUP = "https://www.chalmers.se/en/departments/e2/research/communications-antennas-and-optical-networks/communication-systems/"
CROSSNET = "https://sites.google.com/site/hwymeers/research-group?authuser=0"

LAB = {
    "name": "IMPACT",
    "long": "Impairment-Aware Communication and Sensing Technologies",
    "tagline": "Hardware-aware ISAC for future wireless networks",
}

BIO = [  # a string is a paragraph; a list is a bullet list
    "I am a Senior Researcher and Docent in the <a href='" + CS_GROUP + "'>Communication Systems</a> group at Chalmers "
    "University of Technology, where I lead the <b>IMPACT</b> team within the <a href='" + CROSSNET + "'>CROSSNET</a> group. "
    "I work on signal processing for integrated sensing and communication (ISAC), radio localization and "
    "distributed sensing in 6G networks.",
    "This work follows two main threads, illustrated in these <a href='slides/#slide-1'>interactive slides</a>:",
    ["<b>Fundamentals of ISAC</b>: performance limits, <a href='slides/#slide-5'>communication–sensing trade-offs</a>, "
     "<a href='slides/#slide-6'>waveform and receiver design</a>, "
     "and mitigation and <a href='slides/#slide-8'>exploitation</a> of non-idealities such as intercarrier interference and "
     "<a href='slides/#slide-7'>phase noise</a>.",
     "<b>Distributed ISAC</b>: phase-coherent localization, <a href='slides/#slide-9'>sensing privacy</a>, <a href='slides/#slide-10'>multistatic sensing</a> and imaging, with an emphasis on "
     "exploiting <a href='slides/#slide-11'>large, sparsely sampled apertures</a> while addressing challenges in ambiguity resolution, synchronization "
     "and resource allocation."],
    "My <a href='research.html'>research</a> is <a href='projects.html'>funded</a> by the Swedish "
    "Research Council (VR Starting Grant), Vinnova, WASP and the European "
    "Commission, including an earlier Marie Skłodowska-Curie Fellowship.",
    "I serve as an Associate Editor for the "
    "<i>IEEE Transactions on Signal Processing</i> and the <i>IEEE Transactions on Communications</i>, and have "
    "previously served as an Associate Editor for the <i>IEEE Transactions on Mobile Computing</i>.",
]

# Interactive slides: (slide number, title, one-line question). The deck itself is copied by build.py.
SLIDES = [
    ("Basics", "purple", [(3, "Monostatic sensing", "What does the base station hear back?"),
                          (4, "OFDM model", "Where do range and velocity appear in the signal?")]),
    ("Trade-offs", "blue", [(5, "Constellation", "Which symbols suit data, and which suit sensing?"),
                            (6, "Power allocation", "Which subcarriers should receive the power?")]),
    ("Phase noise", "amber", [(7, "Phase noise and distance", "Why does a distant target look noisier?"),
                              (8, "Phase noise as a friend", "Can phase noise reveal the true range?"),
                              (9, "Sensing privacy", "Can a poor oscillator keep an eavesdropper from sensing?")]),
    ("Distributed ISAC", "teal", [(10, "Location-dependent phase noise", "Does the target location matter?"),
                                  (11, "Impact of deployment", "What if the access points are spread out?")]),
]

# Research areas. "pubs" lists publication ids from pubs.json shown as key papers.
RESEARCH = [
    {
        "key": "impairments", "color": "purple", "title": "Impairment-aware ISAC",
        "tag": "Embracing hardware impairments for sensing",
        "text": "Phase noise, inter-carrier interference, inter-symbol interference and synchronization errors are usually "
                "treated as nuisances to be mitigated in ISAC systems. We propose a fundamental rethinking of the role of "
                "such impairments from foe to friend and investigate how they can be exploited to enhance sensing "
                "performance. For example, phase noise can be used to resolve range ambiguity in monostatic ISAC or to "
                "protect sensing privacy in bistatic ISAC.",
        "pubs": ["J29", "J17", "J40", "J33", "C66", "C65"],
    },
    {
        "key": "coherent", "color": "teal", "title": "Phase-coherent distributed sensing",
        "tag": "Coherent sensing with sparse distributed apertures",
        "text": "Distributed MIMO and cell-free networks can sense and localize with very high resolution under "
                "phase-coherent operation. We study joint localization and synchronization, multistatic "
                "sensing and radio imaging in distributed ISAC systems.",
        "pubs": ["J47", "J48", "C67", "C55", "C47", "J23"],
    },
    {
        "key": "tradeoffs", "color": "blue", "title": "Fundamental trade-offs and waveforms",
        "tag": "ISAC trade-offs and waveform design",
        "text": "We characterize the trade-offs between communication and sensing in monostatic and bistatic ISAC, and "
                "design OFDM and OTFS waveforms, resource allocations and receivers that take into account these trade-offs.",
        "pubs": ["J52", "J38", "J15", "J34", "C49", "C19"],
    },
    {
        "key": "trust", "color": "amber", "title": "Trustworthy positioning and sensing",
        "tag": "Vehicular and satellite positioning, security and privacy",
        "text": "Positioning and sensing with reconfigurable intelligent surfaces, vehicular sidelinks and LEO "
                "satellites, together with security and privacy of ISAC: jamming, spoofing and location privacy.",
        "pubs": ["J71", "J42", "J68", "J66", "J45", "J51"],
    },
]

DEMOS = [  # experimental demonstrations: (title, text, links[(label,url)]). Source: Experimental Demonstrations/readme.txt
    ("Joint radar and communication for vehicles",
     "Radar-communication experiments with OFDM and FMCW waveforms in the Vinnova FFI project RADCOM2.",
     [("Project video", "https://www.youtube.com/watch?v=1Rj3P7vGWXE")]),
    ("5G mmWave vehicle positioning",
     "Positioning a vehicle with a commercial 5G mmWave base station in the FFI project B5GPOS.",
     [("Demo video", "https://www.youtube.com/watch?v=wAV0_uMpSDo")]),
    ("OFDM ranging at 28 GHz",
     "Measured impact of modulation order and receiver design on sidelobes and range estimation in monostatic ISAC.",
     [("IEEE TWC 2025", "https://doi.org/10.1109/TWC.2025.3563197")]),
    ("OFDM ranging at 60 GHz",
     "Ranging of a target with OFDM using the IMDEA Networks setup.",
     [("IEEE Comm. Mag. 2021", "https://doi.org/10.1109/MCOM.011.2100339")]),
    ("Distributed MIMO localization",
     "Localization with a high-speed sigma-delta-over-fiber D-MIMO testbed.",
     [("IEEE MWCL 2022", "https://doi.org/10.1109/LMWC.2022.3157144")]),
    ("Access point deployment in D-MIMO ISAC",
     "Impact of deployment on localization accuracy in D-MIMO ISAC.",
     [("IEEE Wireless Comm. 2025", "https://doi.org/10.1109/MWC.007.2400117")]),
    ("RIS-enabled self-localization with FMCW radar",
     "Self-localization of an FMCW radar from its reflections off a reconfigurable surface, demonstrated with real measurements.",
     [("IEEE TVT 2025", "https://doi.org/10.1109/TVT.2025.3580602")]),
    ("AoD estimation with derivative beams",
     "Angle-of-departure estimation with derivative beams, demonstrated with QAMCOM in the EU project Hexa-X (deliverable D3.3).",
     [("Hexa-X D3.3, Sec. 5.2.1 (PDF)", "assets/docs/Hexa_X_D3_3_Localization_Sensing.pdf#page=88")]),
    ("Wi-Fi sensing under spoofing and jamming",
     "Wi-Fi sensing experiments on how spoofing and jamming affect OFDM range-Doppler maps.",
     [("IEEE IoT-J 2025", "https://doi.org/10.1109/JIOT.2025.3527062")]),
]

PROJECTS = [  # (name, funder, period, role, description, url or None, current?)
    ("6G-PERCEF", "Swedish Research Council (VR), Starting Grant, 4.4 MSEK", "2025–2028", "PI",
     "Localization and sensing for perceptive cell-free networks towards 6G.", "https://research.chalmers.se/en/project/11971", True),
    ("AIR-SENSE-6G", "Vinnova, planning grant, 500 kSEK", "2026–2027", "PI",
     "Planning grant for an SNS JU application in 2027.",
     "https://www.vinnova.se/en/p/air-sense-6g---planning-grant-for-an-sns-ju-2027-proposal/", True),
    ("Distributed multi-modal traffic monitoring", "Chalmers Transport Area of Advance, 2 MSEK", "2025–2026", "PI",
     "Distributed multi-modal traffic monitoring with 6G networks: from compression to semantics.",
     "https://research.chalmers.se/en/project/11676", True),
    ("ISLANDS", "European Commission, MSCA Doctoral Network, 2.7 MEUR", "2024–2027", "co-PI",
     "Integrated sensing and communications for future vehicular systems.", "https://www.islands-mscadoctoralnetwork.eu/", True),
    ("HDD-MIMO", "WASP, academic Ph.D. project, 2.7 MSEK", "2024–2028", "co-PI",
     "High-definition distributed MIMO positioning and sensing for 6G.", "https://research.chalmers.se/en/project/11686", True),
    ("DAVE-JCAS", "WASP, industrial Ph.D. project, 2.7 MSEK", "2024–2028", "co-PI",
     "Distributing antennas on vehicles for extreme joint communication and sensing.", None, True),
    ("6G-DISAC", "European Commission, SNS JU", "", "task leader",
     "Distributed sensing and localization algorithms.", "https://www.6gdisac-project.eu/", True),
    ("Semantic-aware 6G", "Chalmers ICT Area of Advance, seed project, 300 kSEK", "2025", "PI",
     "A 6G semantic-aware approach for distributed communication, sensing and control.", None, False),
    ("Multi-layer security for transportation", "Chalmers Transport Area of Advance, seed project, 500 kSEK", "2024", "PI",
     "Towards a multi-layer security vision for transportation systems in the 6G era.", "https://research.chalmers.se/en/project/11935", False),
    ("B5GPOS", "Vinnova FFI, 20 MSEK", "2023–2025", "researcher",
     "Beyond 5G positioning for vehicles.", "https://www.vinnova.se/en/p/beyond-5g-positioning/", False),
    ("RADCOM2", "Vinnova FFI, 20 MSEK", "2022–2024", "WP leader",
     "Joint radar and communication for next-generation automotive applications.",
     "https://www.vinnova.se/en/p/joint-radar-and-communication-for-next-generation-automotive-applications/", False),
    ("Hexa-X and Hexa-X-II", "European Commission, 6G flagship projects", "", "researcher",
     "6G positioning, sensing and situational awareness.", "https://hexa-x-ii.eu/", False),
    ("RISE-6G", "European Commission, H2020", "", "researcher",
     "Reconfigurable intelligent surfaces for localization and sensing.", "https://rise-6g.eu/", False),
    ("OTFS-RADCOM", "European Commission, MSCA Individual Fellowship, 200 kEUR", "2020–2022", "PI",
     "A new waveform for joint radar and communications beyond 5G.", "https://cordis.europa.eu/project/id/888913", False),
    ("Traffic signal control", "Chalmers E2 seed grant, 250 kSEK", "2019", "PI",
     "Traffic signal control for large-scale vehicular networks.", None, False),
]

# People. role: "main" = main supervisor, "co" = co-supervisor/mentor
PEOPLE = {
    "Postdoctoral researchers": [
        ("Mohammad Mahdi Mojahedian", "Multi-target sensing under phase noise", "main"),
        ("Sauradeep Dey", "D-MIMO positioning", "main"),
        ("Anıl Kurt", "Target-aware tracking in distributed ISAC", "co"),
        ("Priyanka Maity", "High-resolution distributed sensing", "co"),
        ("Sharief Saleh", "NTN localization", "co"),
        ("Navid Amani", "Distributed MIMO radar", "co"),
        ("Alireza Pourafzal", "High-dimensional channel estimation", "co"),
    ],
    "Ph.D. students": [
        ("Yuhao Zhang", "AI-based localization (MSCA-DN ISLANDS)", "main"),
        ("Victor Pettersson", "Phase-coherent vehicular positioning (WASP DAVE-JCAS)", "main"),
        ("Şilan Karadağ", "Multistatic sensing for D-MIMO ISAC", "co"),
        ("José Miguel Mateos-Ramos", "Model-driven AI-based ISAC", "co"),
        ("Mahmut Kemal Ercan", "RIS-aided monostatic sensing (Bilkent University)", "co"),
    ],
    "Visiting Ph.D. students": [
        ("Lucía Pallarés-Rodríguez", "Hybrid monostatic-bistatic sensing under phase noise (UAB), 2026", "co"),
        ("Xi Zhang", "Double-bounce snapshot SLAM (Tampere University), 2026", "co"),
    ],
}
HOMEPAGES = {  # personal websites only, each opened and checked on 2026-12-24
    "Huiping Huang": "https://huipinghuang.work",
    "Moustafa Rahal": "https://moustafarahal.github.io",
}
ALUMNI = [
    ("Venkatesh Tentu", "postdoc, D-MIMO ISAC"),
    ("Huiping Huang", "postdoc, hybrid precoding for positioning"),
    ("Kamran Keykhosravi", "postdoc, RIS-aided localization and sensing"),
    ("Yasaman Ettefagh", "Ph.D., NTN and RIS localization"),
    ("Cüneyd Öztürk", "Ph.D. (Bilkent), RIS-aided localization under impairments"),
    ("Moustafa Rahal", "Ph.D. (CEA-Leti), RIS-aided near-field localization"),
    ("Yangming Lai", "visiting Ph.D. (Fuzhou University), distributed sensing"),
    ("Kecheng Zhang", "visiting Ph.D. (SUSTech), OTFS ISAC"),
    ("Andrea Ramos", "visiting Ph.D. (UPV), sensing-assisted communications"),
    ("Edoardo Talignani", "M.Sc. (Politecnico di Milano), 2025"),
    ("Steven Rivetti", "M.Sc. (Politecnico di Milano), 2022"),
    ("Jacob Larsson", "M.Sc. (Chalmers), 2021"),
]

TALKS = [  # (date, event, title, kind, url or None)
    ("Dec. 2026", "IEEE GLOBECOM 2026, Macau", "From Monostatic to Distributed ISAC: Trade-Offs, Non-Idealities and Imaging Toward 6G and Beyond", "Tutorial", 'https://globecom2026.ieee-globecom.org/events/tut-19-monostatic-distributed-isac-trade-offs-non-idealities-and-imaging-toward-6g-and'),
    ("Dec. 2026", "HKUST, Hong Kong", "Trade-offs and Non-idealities in ISAC Systems: From Monostatic to Multistatic", "Invited talk", 'https://calendar.hkust.edu.hk/events/ece-talks-integrated-sensing-and-communicationstalk-1-beyond-bandwidth-phase-coherent'),
    ("Dec. 2026", "CUHK, Hong Kong", "Trade-offs and Non-idealities in ISAC Systems: From Monostatic to Multistatic", "Invited talk", None),
    ("Nov. 2026", "PolyU, Hong Kong", "Trade-offs and Non-idealities in ISAC Systems: From Monostatic to Multistatic", "Invited talk", None),
    ("Oct. 2026", "IEEE SPS ISAC-TWG Webinar", "Phase-Coherent Localization and Sensing in Distributed ISAC Systems", "Webinar", 'https://signalprocessingsociety.org/events/sps-isac-twg-webinar-phase-coherent-localization-and-sensing-distributed-isac-systems'),
    ("Jun. 2026", "GDR ISAC Day, CNRS, Paris", "Trade-offs and Non-idealities in ISAC Systems: Embracing Impairments for Sensing", "Invited talk", None),
    ("Jun. 2026", "EuCNC & 6G Summit 2026, Málaga", "From Monostatic to Distributed ISAC in 6G: Trade-Offs and Non-Idealities in Sensing and Imaging", "Tutorial", 'https://www.eucnc.eu/?p=1113'),
    ("May 2026", "IEEE CTW 2026, Azores", "Trade-offs and Non-idealities in ISAC Systems: Embracing Impairments for Sensing", "Invited talk", 'https://ctw2026.ieee-ctw.org/events/session-2-integrated-comm-sensing-and-computing-0'),
    ("Apr. 2026", "Chalmers University of Technology", "Trade-offs and Non-idealities in ISAC Systems: Embracing Impairments for Sensing", "Docent lecture", 'https://www.chalmers.se/en/current/calendar/e2-promotion-lecture-for-furkan-keskin-to-oavlonad-docent/'),
    ("Apr. 2026", "IEEE WCNC 2026, Kuala Lumpur", "Integrated Sensing, Communications, and Computing (ISCC): Fundamentals, Trade-Offs, Signal Processing, and Emerging Technologies", "Tutorial", None),
    ("Mar. 2026", "Ghent University", "Trade-offs and Non-idealities in ISAC Systems: From Monostatic to Bistatic", "Invited talk", None),
    ("Mar. 2026", "Huawei Future Device Technology Summit, Helsinki", "AI for Map-based Localization and Sensing", "Invited talk", None),
    ("Jan. 2026", "IEEE JC&S 2026, Ponte di Legno", "From Monostatic to Distributed Joint Communication and Sensing: Trade-Offs, Non-Idealities and Imaging Perspectives", "Tutorial", None),
    ("Dec. 2025", "Radar 2035 Workshop, Gothenburg", "Trade-offs and Non-idealities in ISAC Systems", "Invited talk", None),
    ("Nov. 2025", "University of Southampton, University of Surrey, UCL", "Trade-offs and Non-idealities in ISAC Systems: From Monostatic to Bistatic", "Invited talks", 'https://www.c-iot.ecs.soton.ac.uk/node/939'),
    ("Nov. 2025", "Chalmers SAFER Seminars", "Multi-Domain Security for ISAC-Empowered Transportation: Challenges and Opportunities", "Seminar", None),
    ("Aug. 2025", "IEEE SPS ISAC-TWG Webinar", "Trade-offs and Non-idealities in ISAC Systems: From Monostatic to Bistatic", "Webinar", 'https://rc.signalprocessingsociety.org/isac-twg-webinars/sps_edu_web_furkankeskin_082825'),
    ("Jun. 2025", "Carleton University, NTN Lab Inaugural Workshop, Ottawa", "Trade-offs and Non-idealities in ISAC Systems: From Monostatic to Bistatic", "Keynote", None),
    ("Mar. 2025", "IEEE WCNC 2025, Milan", "Fundamentals and System Design of Radio Localization in 6G Ground-Air-Space Networks", "Tutorial", None),
    ("Oct. 2024", "Swe-CTW 2024, Gothenburg", "Trade-offs and Non-idealities in Monostatic ISAC Systems", "Invited talk", None),
    ("May 2024", "Politecnico di Milano", "Trade-offs and Non-idealities in Monostatic ISAC Systems; V2X Sidelink Positioning in FR1", "Invited talks", None),
    ("Mar. 2024", "ELLIIT Distinguished Lecture, Linköping University", "Integrated Sensing, Localization and Communications Towards 6G under Non-Idealities: Mitigation and Exploitation Strategies", "Distinguished lecture", None),
    ("Feb. 2024", "Bosch Corporate Research", "Single- and Multi-band Delay Estimation for Sidelink Positioning", "Invited talk", None),
    ("Oct. 2023", "Nordic Localization Workshop, Linköping", "Radio Localization and Sensing", "Invited talk", None),
    ("Feb. 2023", "Huawei Research Center, Gothenburg", "Convergence of Communications, Localization and Sensing: The Path Towards 6G", "Invited talk", None),
]

TEACHING = [  # (role and course, period, topic)
    ("Co-lecturer, SSY135 Wireless Communications (M.Sc.), Chalmers", "Spring 2027", "Radio localization and sensing"),
    ("Guest lecturer (M.Sc.), Chungnam National University, South Korea", "Summer 2025",
     "Trade-offs in monostatic and bistatic ISAC; non-idealities in monostatic ISAC"),
    ("Guest lecturer, SSY135 Wireless Communications (M.Sc.), Chalmers", "Spring 2025", "Radio sensing"),
    ("Guest lecturer (M.Sc.), Chungnam National University, South Korea", "Fall 2024", "ISAC foundations"),
]

EDITORIAL = [  # (journal, role, period)
    ("IEEE Transactions on Signal Processing", "Associate Editor", "2026–"),
    ("IEEE Transactions on Communications", "Associate Editor", "2024–"),
    ("IEEE Transactions on Mobile Computing", "Associate Editor", "2025–2026"),
]
SERVICE = [  # (heading, [(period, what, detail)])
    ("Conference Organization", [
        ("2026", "Special Session Organizer, IEEE ISAC 2026, Lisbon", "6G ISAC Security and Privacy"),
        ("2026", "Panel Organizer, IEEE ICC 2026", "Integration of Sensing and Communication with Physical AI"),
        ("2026", "Winter School Co-Organizer, IEEE JC&S 2026", ""),
        ("2025", "Track Co-Chair, IEEE VTC 2025-Spring", "Positioning, Navigation and Sensing"),
    ]),
    ("Community Roles", [
        ("2026–", "Member, EURASIP Technical Area Committee", "Signal Processing for Communications and Networking"),
        ("2024–", "WASP Affiliated Faculty", ""),
        ("2023–", "Co-Organizer, Distinguished Seminar Series", "Communication Systems Group, Chalmers"),
        ("2024", "Chalmers Delegate, ETSI ISG ISAC", ""),
    ]),
    ("Ph.D. and Licentiate Theses", [
        ("2027", "External Pre-Examiner, University of Oulu", "Ph.D. Thesis of Tianyu Fang"),
        ("2026", "Committee Member, Ghent University", "Ph.D. Thesis of José Miguel Menéndez Sánchez"),
        ("2024", "Discussion Leader, Linköping University", "Licentiate Thesis of Ahmet Kaplan"),
    ]),
    ("Reviewing and Membership", [
        ("", "Reviewer for IEEE Journals", "TSP, TWC, TCOM, TVT, JSTSP and JSAC"),
        ("", "IEEE Senior Member", "Signal Processing, Communications and Vehicular Technology Societies"),
    ]),
]

AWARDS = [  # (year, text, [(link label, url)]); links from the CV
    ("2024", "Swedish Research Council (VR) Starting Grant (6G-PERCEF)",
     [("Project", "https://research.chalmers.se/en/project/11971"),
      ("News", "https://www.chalmers.se/en/current/news/e2-research-project-in-6g-receives-funding-from-the-swedish-research-council/")]),
    ("2020–2022", "EU Marie Skłodowska-Curie Individual Fellowship (OTFS-RADCOM)",
     [("Project", "https://cordis.europa.eu/project/id/888913")]),
    ("2019", "IEEE Turkey Section Best Ph.D. Thesis Award",
     [("News", "https://ee.bilkent.edu.tr/en/index.php/all-news/phd-graduate-receives-ieee-turkey-doctoral-thesis-award/")]),
]

CAREER = [
    ("2026–", "Senior Researcher, Chalmers University of Technology"),
    ("2022–2026", "Researcher, Chalmers University of Technology"),
    ("2020–2022", "Researcher and MSCA Fellow, Chalmers University of Technology"),
    ("2018–2019", "Postdoctoral Researcher, Chalmers University of Technology"),
    ("2016–2018", "Research and Teaching Assistant, Bilkent University"),
    ("2015–2016", "Radar Systems Engineer, ASELSAN, Turkey"),
    ("2012–2015", "Systems Engineer, MIKES, Turkey"),
]
EDUCATION = [  # (year, degree, thesis title or None, thesis url or None)
    ("2026", "Docent in Communication Systems, Chalmers University of Technology", None, None),
    ("2018", "Ph.D., Electrical and Electronics Engineering, Bilkent University",
     "Visible Light Positioning Systems: Fundamental Limits, Algorithms and Resource Allocation Approaches",
     "https://repository.bilkent.edu.tr/bitstream/handle/11693/47870/PhD_Thesis_Musa_Furkan_Keskin.pdf?sequence=1&isAllowed=y"),
    ("2012", "M.Sc., Electrical and Electronics Engineering, Bilkent University",
     "Image Processing Methods for Computer-Aided Interpretation of Microscopic Images",
     "https://repository.bilkent.edu.tr/items/6bf9f7b6-3dc8-4ab3-a75a-19ece2c554b2"),
    ("2010", "B.Sc., Electrical and Electronics Engineering, Bilkent University", None, None),
]

# ------------------------------------------------------------------ search engines and link previews
# One description per page (shown under the title in search results; about 150 characters)
DESCRIPTIONS = {
    "index.html": "Musa Furkan Keskin, Senior Researcher at Chalmers University of Technology, works on integrated sensing and communication (ISAC), radio localization and distributed sensing in 6G.",
    "research.html": "Research of the IMPACT team at Chalmers: ISAC under phase noise and other hardware impairments, phase-coherent distributed sensing, ISAC trade-offs and trustworthy positioning.",
    "publications.html": "Journal articles, conference papers, book chapters and preprints by Musa Furkan Keskin on ISAC, OFDM radar, radio localization, phase noise and 6G.",
    "slides.html": "Interactive slides on integrated sensing and communication (ISAC): move the sliders to explore rate and sensing trade-offs, phase noise, privacy and distributed sensing.",
    "projects.html": "Research projects of Musa Furkan Keskin at Chalmers on 6G localization, sensing and ISAC, including 6G-PERCEF, AIR-SENSE-6G, ISLANDS and HDD-MIMO.",
    "people.html": "Postdoctoral researchers, Ph.D. students, visitors and alumni working with Musa Furkan Keskin at Chalmers on ISAC, localization and distributed sensing.",
    "talks.html": "Tutorials, invited talks and teaching by Musa Furkan Keskin on ISAC trade-offs, hardware non-idealities and radio localization, including IEEE GLOBECOM 2026.",
    "cv.html": "CV of Musa Furkan Keskin: Senior Researcher and Docent at Chalmers, positions, education, grants and awards, editorial boards and academic service.",
}
NAME_VARIANTS = ["Furkan Keskin", "M. F. Keskin"]
KNOWS_ABOUT = ["Integrated sensing and communication (ISAC)", "Radio localization", "Distributed sensing", "Phase noise",
               "Hardware impairments", "OFDM radar", "6G", "Signal processing"]
SLIDES_PREVIEW = "assets/img/slides-preview.png"  # 1200 x 630, shown when the slides are shared
# Codes from Google Search Console and Bing Webmaster Tools (the "content" part of the HTML tag)
VERIFICATION = {"google-site-verification": "", "msvalidate.01": ""}
