# data.py

SITE = {
    "name": {
        "en": "DPJ Education Center",
        "si": "DPJ අධ්‍යාපන ආයතනය"
    }
}

CONTACT = {
    "phone": "070 417 52 77",
    "email": "info@dpjedu.lk",
    "address_lines": [
        "DPJ Education Center",
        "Kirillawala, Kadawatha",
        "Sri Lanka"
    ]
}

def teacher(slug, name_en, name_si, phone, photo, cover,
            bio_en, bio_si, qual_en, qual_si,
            grades_en=None, grades_si=None, gallery=None):
    return {
        "slug": slug,
        "name_en": name_en,
        "name_si": name_si,
        "phone": phone,
        "photo": photo,
        "cover": cover,
        "bio_en": bio_en,
        "bio_si": bio_si,
        "qual_en": qual_en,
        "qual_si": qual_si,
        "grades_en": grades_en or [],
        "grades_si": grades_si or [],
        "gallery": gallery or []
    }


SUBJECTS = [

    # MATHS
    {
        "slug": "maths",
        "name_en": "Mathematics",
        "name_si": "ගණිතය",
        "teachers": [
            teacher(
                "maths-1", "Ruchira Wagmi Samarasinghe", "රුචිර වාග්මී සමරසිංහ", "0771234567",
                "teacher1.jpg", "cover1.jpg",
                "Exam-focused math with problem-solving drills and past paper mastery.",
                "විභාග කේන්ද්‍රගත ගණිතය — ප්‍රශ්න විසඳීම හා පසුගිය ප්‍රශන පත් mastery.",
                "B.Sc. Mathematics (Kelaniya)",
                "B.Sc. Mathematics (Kelaniya)",
                grades_en=["Grade 6","Grade 7","Grade 8","Grade 9","Grade 10","Grade 11"],
                grades_si=["6 ශ්‍රේණිය","7 ශ්‍රේණිය","8 ශ්‍රේණිය","9 ශ්‍රේණිය","10 ශ්‍රේණිය","11 ශ්‍රේණිය"],
                gallery=[]
            ),
            teacher(
                "maths-2", "Chamin Perera", "චමින් පෙරේරා", "0779876543",
                "teacher2.jpg", "cover2.jpg",
                "Clear theory with fast short methods for scoring high.",
                "පැහැදිලි සද්ධාන්ත හා ඉක්මන් ක්‍රම — ඉහළ ලකුණු සඳහා.",
                "B.Sc. Eng. (Moratuwa)",
                "යාන්ත්‍රික ඉංජි. B.Sc. (මොරටුව)",
                grades_en=["Grade 8","Grade 9","Grade 11"],
                grades_si=["8 ශ්‍රේණිය","9 ශ්‍රේණිය","11 ශ්‍රේණිය"],
                gallery=[]
            ),
        ]
    },

    # SCIENCE
    {
        "slug": "science",
        "name_en": "Science",
        "name_si": "විද්‍යාව",
        "teachers": [
            teacher(
                "science-1", "Nimashi Semage", "නිමාශි සේමගේ", "0701112233",
                "teacher3.jpg", "cover3.jpg",
                "Concepts taught with live demos and lab-style experiments.",
                "ජීවිතමය ආදර්ශ හා පරීක්ෂණ සමඟ සංකල්ප ඉගැන්වීම.",
                "B.Sc. Biological Science (Colombo)",
                "ජීව විද්‍යා B.Sc. (කොළඹ)",
                grades_en=["Grade 7","Grade 8","Grade 9","Grade 10"],
                grades_si=["7 ශ්‍රේණිය","8 ශ්‍රේණිය","9 ශ්‍රේණිය","10 ශ්‍රේණිය"],
                gallery=[]
            ),
            teacher(
                "science-2", "Vidura Perera", "විදුර පෙරේරා", "0715566778",
                "teacher4.jpg", "cover4.jpg",
                "Real-world examples for durable understanding.",
                "විද්‍යාව: 9 | 10 | 11",
                "B.Sc. Biological science (Kelaniya)",
                "B.Sc. Biological science (Kelaniya)",
                grades_en=["Grade 6","Grade 7","Grade 8","Grade 9","Grade 10","Grade 11"],
                grades_si=["6 ශ්‍රේණිය","7 ශ්‍රේණිය","8 ශ්‍රේණිය","9 ශ්‍රේණිය","10 ශ්‍රේණිය","11 ශ්‍රේණිය"],
                gallery=[]
            ),
        ]
    },

    # SINHALA
    {
        "slug": "sinhala",
        "name_en": "Sinhala",
        "name_si": "සිංහල",
        "teachers": [
            teacher(
                "sinhala-1", "Charumukha Ratnayake", "චාරුමුඛ රත්නායක", "0719988776",
                "teacher5.jpg", "cover5.jpg",
                "Grammar + essay structure with scoring techniques.",
                "6–11 ශ්‍රේණි සිංහල",
                "B.A + M.A (Sinhala)",
                "B.A + M.A (සිංහල)",
                grades_en=["Grade 6","Grade 7","Grade 8","Grade 9","Grade 10","Grade 11"],
                grades_si=["6 ශ්‍රේණිය","7 ශ්‍රේණිය","8 ශ්‍රේණිය","9 ශ්‍රේණිය","10 ශ්‍රේණිය","11 ශ්‍රේණිය"],
                gallery=[]
            ),
        ]
    },

    # ENGLISH
    {
        "slug": "english",
        "name_en": "English",
        "name_si": "ඉංග්‍රීසි",
        "teachers": [
            teacher(
                "english-1", "Duminda Weerasinghe", "දුමින්ද වීරසිංහ", "0774532123",
                "teacher6.jpg", "cover6.jpg",
                "Spoken English + syllabus mastery with interactive sessions.",
                "කතා ඉංග්‍රීසි හා පාසල් සංග්‍රහය.",
                "B.A. English (Jaffna)",
                "ඉංග්‍රීසි BA (යාපනය)",
                grades_en=["Grade 6","Grade 7","Grade 8","Grade 9","Grade 10","Grade 11"],
                grades_si=["6 ශ්‍රේණිය","7 ශ්‍රේණිය","8 ශ්‍රේණිය","9 ශ්‍රේණිය","10 ශ්‍රේණිය","11 ශ්‍රේණිය"],
                gallery=[]
            ),
        ]
    },

    # ELOCUTION
    {
        "slug": "elocution",
        "name_en": "English Elocution",
        "name_si": "ඉංග්‍රීසි කථනය",
        "teachers": [
            teacher(
                "elocution-1", "Chaturani Dammalage", "චතුරාණි දම්මලගේ", "0712233445",
                "teacher7.jpg", "cover7.jpg",
                "Spoken English for kids.",
                "Spoken English for kids.",
                "LWMS Registered",
                "LWMS Registered",
                grades_en=["Grade 6","Grade 7","Grade 8","Grade 9","Grade 10","Grade 11"],
                grades_si=["6 ශ්‍රේණිය","7 ශ්‍රේණිය","8 ශ්‍රේණිය","9 ශ්‍රේණිය","10 ශ්‍රේණිය","11 ශ්‍රේණිය"],
                gallery=[]
            ),
        ]
    },

    # HISTORY
    {
        "slug": "history",
        "name_en": "History",
        "name_si": "ඉතිහාසය",
        "teachers": [
            teacher(
                "history-1", "Indika Bopage", "ඉන්දික බෝපගේ", "0713456789",
                "teacher8.jpg", "cover8.jpg",
                "Timeline-based learning.",
                "දශකයකට අධික අත්දැකීම්.",
                "B.A. (Kelaniya)",
                "B.A. (Kelaniya)",
                grades_en=["Grade 6","Grade 7","Grade 8","Grade 9","Grade 10","Grade 11"],
                grades_si=["6 ශ්‍රේණිය","7 ශ්‍රේණිය","8 ශ්‍රේණිය","9 ශ්‍රේණිය","10 ශ්‍රේණිය","11 ශ්‍රේණිය"],
                gallery=[]
            ),
        ]
    },

    # COMMERCE
    {
        "slug": "commerce",
        "name_en": "Commerce",
        "name_si": "වාණිජ්‍ය",
        "teachers": [
            teacher(
                "commerce-1", "Ruchira Suraweera", "රුචිරා සුරවීර", "0718765432",
                "teacher9.jpg", "cover9.jpg",
                "Accounting concepts with quick revision.",
                "ගිණුම්කරණ ක්ෂණික අවලෝකන.",
                "B.Com (Sri Jayewardenepura)",
                "වණිජ්‍ය උපාධිය (japura)",
                grades_en=["Grade 10","Grade 11"],
                grades_si=["10 ශ්‍රේණිය","11 ශ්‍රේණිය"],
                gallery=[]
            ),
        ]
    },

    # ICT
    {
        "slug": "ict",
        "name_en": "ICT",
        "name_si": "තොරතුරු තාක්ෂණය",
        "teachers": [
            teacher(
                "ict-1","Diluk Chamika", "ඩිලුක් චාමික", "0717654549",
                "teacher10.jpg", "cover10.jpg",
                "Understands children's learning styles.",
                "දරුවන්ගේ හිත හඳුනන ගුරුවරයෙකි.",
                "BICT (Hons) Software Systems (UOK)",
                "BICT (Hons) Software Systems (UOK)",
                grades_en=["Grade 6","Grade 7","Grade 8","Grade 9","Grade 10","Grade 11"],
                grades_si=["6 ශ්‍රේණිය","7 ශ්‍රේණිය","8 ශ්‍රේණිය","9 ශ්‍රේණිය","10 ශ්‍රේණිය","11 ශ්‍රේණිය"],
                gallery=[]
            ),
        ]
    },

    # TAMIL
    {
        "slug": "tamil",
        "name_en": "Tamil",
        "name_si": "දෙමළ",
        "teachers": [
            teacher(
                "tamil-1", "Samanmali Senadheera", "සමන්මලී සේනාධීර", "0713344556",
                "teacher11.jpg", "cover11.jpg",
                "Foundation Tamil with vocabulary drills.",
                "ශබ්ද කෝෂ පුහුණු සමඟ මූලික දෙමළ.",
                "B.A. Tamil",
                "දෙමළ BA",
                grades_en=["Grade 6","Grade 7","Grade 8","Grade 9"],
                grades_si=["6 ශ්‍රේණිය","7 ශ්‍රේණිය","8 ශ්‍රේණිය","9 ශ්‍රේණිය"],
                gallery=[]
            ),
        ]
    },

    # DANCE
    {
        "slug": "dance",
        "name_en": "Dancing",
        "name_si": "නර්තනය",
        "teachers": [
            teacher(
                "dance-1", "Samanmali Senadheera", "සමන්මලී සේනාධීර", "0712233765",
                "teacher12.jpg", "cover12.jpg",
                "Classical & folk routines with stage practice.",
                "සම්ප්‍රදායික/ජනප්‍රිය නර්තන රීති.",
                "Dip. Performing Arts",
                "නර්තන ඩිප්ලෝමා",
                grades_en=["Grade 6","Grade 7","Grade 8","Grade 9","Grade 10","Grade 11"],
                grades_si=["6 ශ්‍රේණිය","7 ශ්‍රේණිය","8 ශ්‍රේණිය","9 ශ්‍රේණිය","10 ශ්‍රේණිය","11 ශ්‍රේණිය"],
                gallery=[]
            ),
        ]
    },
]
