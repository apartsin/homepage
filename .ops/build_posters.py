"""Build Hebrew one-screen marketing posters for student projects.

Writes teaching/posters/<slug>.html. Copy lives in POSTERS below (one dict per project).
Run: /c/Python314/python .ops/build_posters.py
"""
import html
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "teaching", "posters")

TRACKS = {
    "vision": {"accent": "#0f766e", "soft": "#e6f4f1", "deep": "#0b4f4a",
               "course_href": "../../courses/hos/series/vision-ai.html"},
    "language": {"accent": "#3b3fb6", "soft": "#ecedfb", "deep": "#26297a",
                 "course_href": "../../courses/hos/series/language-ai.html"},
}

POSTERS = [
    {
        "slug": "stormvision",
        "track": "vision",
        "name": "StormVision",
        "image": "../../assets/courses/hit-cs/genaihit-cs-2025f/img-015-7934f5162f.png",
        "image_alt": "מסך על סיפון ספינה שמסמן אדם בתוך הים הסוער",
        "headline": "מאתרים אדם במים, גם בלב הסערה",
        "hook": "כשהים גועש, קשה מאוד לזהות מישהו שנפל למים.",
        "built": "מערכת בינה מלאכותית שמנתחת צילומים מרחפן או מספינה ומזהה בני אדם בתוך ים סוער.",
        "tags": ["ראייה ממוחשבת", "רחפנים", "הצלה בים"],
        "students": "שלו כהן, תומר עטיה, נועם חדד",
        "course": "מודלים גנרטיביים עמוקים",
        "where": "מכון טכנולוגי חולון, סתיו 2025",
    },
    {
        "slug": "solarscout",
        "track": "vision",
        "name": "SolarScout",
        "image": "../../assets/courses/biu-ds/dgm-biu-ds-2026s/solarscout.png",
        "image_alt": "שכונת בתים במבט מלמעלה, עם פאנלים סולאריים זוהרים על חלק מהגגות",
        "headline": "מוצאים את המקום הנכון לפאנל סולארי",
        "hook": "לא כל גג מתאים לפאנלים סולאריים, ולא כל מקום על הגג מתאים באותה מידה.",
        "built": "מערכת שמסתכלת על תמונה של גגות ומציעה איפה כדאי להציב פאנלים. הבינה המלאכותית למדה את זה לבד, בלי שאף אחד סימן לה דוגמאות: מודל יוצר \"מחק\" פאנלים מתמונות, והיא למדה להחזיר אותם למקום.",
        "tags": ["בינה מלאכותית יוצרת", "ראייה ממוחשבת", "אנרגיה סולארית"],
        "students": "דנית אבוקסיס שיפמן, דוד לוין",
        "course": "מודלים גנרטיביים עמוקים",
        "where": "אוניברסיטת בר-אילן, אביב 2026",
    },
    {
        "slug": "lazyspondai",
        "track": "language",
        "name": "LazyspondAI",
        "image": "../../assets/courses/hit-cs/llmhit-cs-2026s/lazyspond.png",
        "image_alt": "טלפון שממנו יוצאות הודעות, ורובוט שממיין אותן לסלים",
        "headline": "האינסטגרם עונה ללקוחות בעצמו",
        "hook": "עסקים מקבלים באינסטגרם המון הודעות, ולא קל לדעת על איזו לענות קודם.",
        "built": "בינה מלאכותית שקוראת הודעות באינסטגרם, בעברית וגם ב\"עברנגלית\", וממיינת אותן: לקוח שמתעניין, בקשת עזרה, ספאם או סתם צ'אט. כך אפשר לענות עליהן אוטומטית.",
        "tags": ["מודלי שפה", "צ'אטבוטים", "עברית"],
        "students": "עמית יהושפט, אגם מרדכי",
        "course": "מודלי שפה גדולים וסוכנים",
        "where": "מכון טכנולוגי חולון, אביב 2026",
    },
]

DGM_HIT = ("מודלים גנרטיביים עמוקים", "מכון טכנולוגי חולון, סתיו 2025")
DGM_BIU = ("מודלים גנרטיביים עמוקים", "אוניברסיטת בר-אילן, אביב 2026")
LLM_HIT_26S = ("מודלי שפה גדולים וסוכנים", "מכון טכנולוגי חולון, אביב 2026")
LLM_HIT_25F = ("מודלי שפה גדולים וסוכנים", "מכון טכנולוגי חולון, סתיו 2025")
LLM_HIT_25S = ("מודלי שפה גדולים וסוכנים", "מכון טכנולוגי חולון, אביב 2025")
MED_HIT_26S = ("מודלי שפה גדולים ברפואה", "מכון טכנולוגי חולון, אביב 2026")
MED_HIT_25S = ("מודלי שפה גדולים ברפואה", "מכון טכנולוגי חולון, אביב 2025")
A = "../../assets/courses/"


def P(slug, track, name, image, alt, headline, hook, built, tags, students, course):
    return {"slug": slug, "track": track, "name": name, "image": os.path.normpath(A + image).replace("\\", "/"), "image_alt": alt,
            "headline": headline, "hook": hook, "built": built, "tags": tags,
            "students": students, "course": course[0], "where": course[1]}


POSTERS += [
    P("swellsight", "vision", "SWELLSight", "hit-cs/genaihit-cs-2025f/img-003-480cb53a0d.png",
      "מצלמה על חוף הים מצלמת גל גדול",
      "מודדים את הגלים מתוך סרטון גלישה",
      "גולשים רוצים לדעת מה הים מציע, אבל קשה להעריך גלים בעין.",
      "מערכת ראייה ממוחשבת שצופה בסרטוני גלישה ומעריכה אוטומטית את התכונות החשובות של הגלים, כמו הגובה שלהם.",
      ["ראייה ממוחשבת", "ניתוח וידאו", "גלישה"], "סם סוטיל, אליה זכאי, שלו אציס", DGM_HIT),
    P("biochem-cropshield", "vision", "BioChem CropShield", "hit-cs/genaihit-cs-2025f/img-006-37f1c12649.png",
      "שורות של צמחי תירס, חלקם בריאים וחלקם פגועים",
      "מה פגע בצמח? ה-AI יודע להבחין",
      "כשעלים נפגעים, חקלאים צריכים לדעת מה הסיבה כדי לטפל נכון.",
      "מערכת שמנתחת תמונות של עלים וצמחים ומבחינה בין נזק שנגרם מחומרים כימיים לבין נזקים מסוג אחר.",
      ["ראייה ממוחשבת", "חקלאות חכמה", "אבחון צמחים"], "אדיר בוקרה, אהרוני כהן, עדן צ'רקצ'י", DGM_HIT),
    P("helmetguard", "vision", "HelmetGuard", "hit-cs/genaihit-cs-2025f/img-007-6dff5ccebc.png",
      "מסך שמסמן פועלי בניין בלי קסדה",
      "שומרים על פועלי הבניין עם מצלמה חכמה",
      "קסדה יכולה להציל חיים, אבל באתר בנייה עמוס קשה לבדוק כל עובד.",
      "מערכת שצופה בווידאו מאתר הבנייה ומזהה אוטומטית עובדים שלא חובשים קסדת מגן.",
      ["ראייה ממוחשבת", "בטיחות בעבודה", "ניתוח וידאו"], "דן קואנקס, נדב גולצ'ה", DGM_HIT),
    P("childsafe-vision", "vision", "ChildSafe Vision", "hit-cs/genaihit-cs-2025f/img-008-1c82355b9e.png",
      "רצפת סלון עם חפצים קטנים ומספריים",
      "עין שנייה שמזהה סכנות לילדים בבית",
      "ילדים קטנים מגיעים לכל מקום, וחפץ קטן על הרצפה יכול להיות מסוכן.",
      "מערכת ראייה ממוחשבת שמזהה בסביבה של הילד חפצים שעלולים לסכן אותו.",
      ["ראייה ממוחשבת", "בטיחות ילדים", "בית חכם"], "סבטלנה גבריס, סמיון אוסטרובסקי, דניאל גונקו", DGM_HIT),
    P("clearsight-adas", "vision", "ClearSight ADAS", "hit-cs/genaihit-cs-2025f/img-009-14d9afbb7c.png",
      "מבט מתוך רכב דרך שמשה רטובה, עם סימון של מכוניות והולכי רגל",
      "הרכב ממשיך לראות גם כשהמצלמה מלוכלכת",
      "בוץ, אבק, טיפות גשם ושלג על המצלמה יכולים לעוור את מערכות הבטיחות ברכב.",
      "רכיב למערכות סיוע לנהג שממשיך לזהות בצורה אמינה את מה שנמצא על הכביש, גם כשהעדשה מכוסה בלכלוך או בטיפות.",
      ["ראייה ממוחשבת", "רכב חכם", "בטיחות בדרכים"], "יובל רובין, שחף לוי, גיא יוגב", DGM_HIT),
    P("runwayguard-vision", "vision", "RunwayGuard Vision", "hit-cs/genaihit-cs-2025f/img-010-68edd56e46.png",
      "מסלול המראה עם סימון של חפצים וכתמים",
      "מסלול נקי, המראה בטוחה",
      "חפץ קטן או כתם על מסלול ההמראה יכולים לסכן מטוס שלם.",
      "מערכת ראייה ממוחשבת שמזהה חפצים זרים וזיהום על מסלולי ההמראה בשדות תעופה.",
      ["ראייה ממוחשבת", "תעופה", "בטיחות"], "יורי מטיאש, אופק איגוד, הדר לבסקי", DGM_HIT),
    P("screenline-inspector", "vision", "ScreenLine Inspector", "hit-cs/genaihit-cs-2025f/img-011-b29e28e93b.png",
      "קו ייצור של מסכי טלוויזיה, אחד מהם סדוק",
      "מוצאים פגמים במסכים לפני שהם יוצאים מהמפעל",
      "מסך עם פיקסל מת או סדק הוא לקוח מאוכזב.",
      "מערכת ביקורת חזותית לקווי ייצור של טלוויזיות, שמזהה פגמים פיזיים במסכים, כמו פיקסלים מתים.",
      ["ראייה ממוחשבת", "תעשייה חכמה", "בקרת איכות"], "עמית וגנסברג, יניב חנניס, אורי צרפתי", DGM_HIT),
    P("parkspot-adas", "vision", "ParkSpot ADAS", "hit-cs/genaihit-cs-2025f/img-013-af5a244329.png",
      "רחוב עירוני עם סימון של מקום חניה פנוי",
      "המכונית מוצאת לכם חניה",
      "חיפוש חניה ברחוב גוזל זמן ועצבים לכל נהג.",
      "רכיב למערכות סיוע לנהג שמאתר אוטומטית מקומות חניה פנויים ברחוב, מתוך מצלמת הרכב בזמן אמת.",
      ["ראייה ממוחשבת", "רכב חכם", "עיר חכמה"], "ליאור ינבו, קיריל ליטווין, סטס שובייב", DGM_HIT),
    P("proheadshot-iq", "vision", "ProHeadshot IQ", "../posters/proheadshot-iq.jpg",
      "תמונת פרופיל במחשב נייד ולידה מד איכות",
      "האם תמונת הפרופיל שלכם מקצועית?",
      "תמונת פרופיל טובה יוצרת רושם ראשון, אבל קשה לשפוט אותה בעצמכם.",
      "מערכת שמעריכה את האיכות של תמונות פורטרט מקצועיות, לפי גורמים כמו תאורה וצללים.",
      ["ראייה ממוחשבת", "צילום", "קריירה"], "דניאל זיו, דניאל בוץ", DGM_HIT),
    P("dermavision-ai", "vision", "DermaVision AI", "hit-cs/genaihit-cs-2025f/img-017-e1eeda891d.png",
      "פנים עם סימון צבעוני של אזורים בעור",
      "מזהים בעיות בעור הפנים מתוך תמונה",
      "אקנה, אדמומיות וכתמים נראים שונה אצל כל אחד, וקשה לדעת מה בדיוק רואים.",
      "מערכת ראייה ממוחשבת שמזהה בעיות בעור הפנים, כמו אקנה, אדמומיות ופיגמנטציה, ומסווגת אותן לפי סוג.",
      ["ראייה ממוחשבת", "טיפוח ובריאות", "ניתוח תמונה"], "רון נוימן, לין שניידר, רעות ששון", DGM_HIT),
    P("poseai-trainer", "vision", "PoseAI Trainer", "hit-cs/genaihit-cs-2025f/img-018-2d45b305e6.png",
      "מתאמן בחדר כושר ומסך שמסמן את תנוחת הגוף שלו",
      "מאמן כושר שרואה כל טעות",
      "תרגיל בתנוחה לא נכונה יכול להוביל לפציעה, ולא תמיד יש מאמן לידכם.",
      "מערכת שמנתחת את התנועות באימון ומזהה טעויות בתנוחת הגוף, ביישור ובתנועה.",
      ["ראייה ממוחשבת", "כושר", "זיהוי תנוחות"], "מאי עדן, רותם פשראל, נופר חתם", DGM_HIT),
    P("sneakerauth-vision", "vision", "SneakerAuth Vision", "../posters/sneakerauth-vision.jpg",
      "מצלמה סורקת שתי נעלי ספורט, אחת מסומנת כמקורית ואחת כמזויפת",
      "מקורי או זיוף? ה-AI בודק את הנעל",
      "נעלי מותג מזויפות נראות היום כמעט כמו האמיתיות.",
      "מערכת ראייה ממוחשבת שבודקת אם נעל מותג מקורית, לפי פרטים חזותיים קטנים.",
      ["ראייה ממוחשבת", "אופנה", "קניות ברשת"], "עמית מיצמכר, טל מיצמכר, דני גורודניצקי", DGM_HIT),
    P("sameroom", "vision", "SameRoom", "hit-cs/genaihit-cs-2025f/img-023-634d6c87ab.png",
      "אותו חדר מצולם פעמיים, בתאורה ובעיצוב שונים",
      "אותו חדר, גם אחרי שינוי מלא",
      "שתי תמונות של אותו חדר יכולות להיראות שונות לגמרי: זווית אחרת, תאורה אחרת, ריהוט אחר.",
      "מערכת שמזהה אם שתי תמונות מציגות את אותו חדר, גם כשהזווית, התאורה והעיצוב השתנו.",
      ["ראייה ממוחשבת", "זיהוי מקומות", "השוואת תמונות"], "ארקדי דוקטורוביץ', אליה מירסון", DGM_HIT),
    P("drum-source-separation", "vision", "Drum Source Separation", "biu-ds/dgm-biu-ds-2026s/drum-source-separation.png",
      "גל קול שמתפצל, ומערכת תופים בצד",
      "מוציאים את התופים מתוך השיר",
      "לפעמים רוצים לשמוע רק את התופים, אבל בשיר מוקלט הכול מעורבב.",
      "מודל שמפריד את ערוץ התופים מתוך הקלטה. הוא אומן מאפס על מוזיקה סינתטית, בלי הקלטות שמוגנות בזכויות יוצרים.",
      ["בינה מלאכותית יוצרת", "מוזיקה", "עיבוד שמע"], "תומר ברוך", DGM_BIU),
    P("human-detection-in-fire-environments", "vision", "FireSight", "biu-ds/dgm-biu-ds-2026s/human-detection-fire.png",
      "דמות אדם בתוך עשן ולהבות",
      "מוצאים אנשים בתוך עשן ואש",
      "בשריפה העשן מסתיר הכול, וכוחות ההצלה צריכים לדעת איפה נמצאים אנשים.",
      "מערכת שמזהה אנשים בסביבות של אש ועשן. את תמונות האימון שלה יצרו בעזרת בינה מלאכותית יוצרת.",
      ["בינה מלאכותית יוצרת", "ראייה ממוחשבת", "הצלה"], "שי רבקין, יוסף שמעון סלע", DGM_BIU),
    P("platestatenet", "vision", "PlateStateNet", "biu-ds/dgm-biu-ds-2026s/platestatenet.png",
      "שלוש צלחות: מלאה, חצי גמורה ונקייה",
      "כמה מהמנה באמת נאכל?",
      "צלחת שחוזרת למטבח מספרת הרבה: האם המנה נאכלה, או נשארה כמעט מלאה?",
      "מערכת שמסווגת את מצב הצלחת (נקייה, גמורה או מלאה) ובודקת אם תמונות סינתטיות עוזרות לה לעבוד טוב יותר בעולם האמיתי.",
      ["בינה מלאכותית יוצרת", "ראייה ממוחשבת", "מזון"], "שלומי בן שטרית, ירדן אביעד, אביטל סקופ", DGM_BIU),
    P("accessscan", "vision", "AccessScan", "biu-ds/dgm-biu-ds-2026s/accessscan.png",
      "כניסה לבניין עם רמפה, במבט של מצלמת אבטחה",
      "בודקים אם הכניסה נגישה לכיסא גלגלים",
      "לאדם בכיסא גלגלים, מדרגה אחת בכניסה יכולה לחסום את הדרך.",
      "מערכת שמזהה אוטומטית אמצעי נגישות בכניסות למבנים, מתוך תמונות בסגנון מצלמת אבטחה שנוצרו בבינה מלאכותית.",
      ["בינה מלאכותית יוצרת", "נגישות", "ראייה ממוחשבת"], "שגיא זינגר, יעל ריינה", DGM_BIU),
    P("home-fall-hazard-classification", "vision", "Fall-Hazard Check", "biu-ds/dgm-biu-ds-2026s/fall-hazard.png",
      "חדר בבית עם סימון של מקומות מסוכנים על הרצפה",
      "מזהים סכנת נפילה בבית מתמונה אחת",
      "נפילה בבית היא סכנה רצינית לאנשים מבוגרים, ולפעמים הסכנה היא פרט קטן על הרצפה.",
      "מערכת שמזהה סכנות נפילה בבית מתוך תמונה אחת של החדר. כל תמונות האימון שלה נוצרו בבינה מלאכותית יוצרת.",
      ["בינה מלאכותית יוצרת", "בטיחות בבית", "ראייה ממוחשבת"], "אבי רושקובן", DGM_BIU),
    P("drone-identification", "vision", "Drone Identification", "biu-ds/dgm-biu-ds-2026s/drone-identification.png",
      "רחפן קטן בשמיים מעוננים",
      "רחפן או ציפור? עד איפה המצלמה מבחינה",
      "רחפן רחוק בשמיים יכול להיראות כמו ציפור או מטוס.",
      "מחקר שבודק עד איזה גודל ומרחק אפשר לזהות רחפנים, ואיך רעש, טשטוש ומצב השמיים משפיעים על הזיהוי.",
      ["ראייה ממוחשבת", "רחפנים", "אבטחה"], "מיכל לאופר", DGM_BIU),
    P("skyler", "language", "Skyler", "hit-cs/llmhit-cs-2026s/skyler.png",
      "רובוט חמוד ליד מטוס נייר ומסך חיפוש טיסות",
      "תגידו לאן, והצ'אטבוט ימצא טיסה",
      "חיפוש טיסות מלא בטפסים, תאריכים ומסננים.",
      "צ'אטבוט לחיפוש טיסות שמבין בקשה בשפה חופשית ומחפש את הטיסה המתאימה דרך שירות הטיסות של Booking.com.",
      ["צ'אטבוטים", "מודלי שפה", "תיירות"], "יונתן זכבסקי, עדי כהן", LLM_HIT_26S),
    P("smart-interview", "language", "Smart Interview", "hit-cs/llmhit-cs-2026s/smart_interview.png",
      "בועת שיחה ומד דירוג עם כוכבים",
      "משוב חכם על תשובות בראיון עבודה",
      "מפתחים בתחילת הדרך יוצאים מראיון בלי לדעת מה היה טוב ומה פחות.",
      "מערכת שמדרגת תשובות של מפתחים מתחילים בראיון עבודה לפי מחוון של שש נקודות, ומסמנת בכל תשובה את החוזקות ואת החולשות.",
      ["מודלי שפה", "קריירה", "משוב אוטומטי"], "שי גיגי, דניאל שצוב", LLM_HIT_26S),
    P("medalert", "language", "MedAlert", "hit-dh/llm-hit-dh-2026s/medalert.png",
      "אמבולנס שולח גלי קול אל מסך בבית החולים",
      "המיון יודע מה מגיע, עוד לפני האמבולנס",
      "בדרך לבית החולים, צוות האמבולנס מדווח בקשר, והדיווח לא תמיד ברור.",
      "מערכת מבוססת מודל שפה שמנתחת דיווחים קוליים רועשים של צוותי חירום לפני ההגעה, וממליצה לאיזה אזור במיון להפנות את המטופל ואיזה מומחה להזמין.",
      ["מודלי שפה", "רפואה דחופה", "בינה מלאכותית ברפואה"], "נופר רפאלי, מיטל גרסי", MED_HIT_26S),
    P("sea-alert", "language", "SEA ALERT", "../posters/sea-alert.jpg",
      "חדר קשר בספינה בלילה סוער, והודעה אחת מסומנת באדום",
      "מזהים קריאת מצוקה בים של הודעות",
      "ספינות שולחות כל הזמן הודעות קשר, ובין כולן צריך לזהות מהר את ההודעה הדחופה.",
      "מערכת לניתוח טקסט שממיינת אוטומטית הודעות ימיות להודעות מצוקה, הודעות ביטחון והודעות שגרה.",
      ["מודלי שפה", "ספנות", "ניתוח טקסט"], "תומר עטיה, אילנה אסטרין", LLM_HIT_25F),
    P("medtruth", "language", "MedTruth", "../posters/medtruth.jpg",
      "מגן רפואי מסנן פוסטים בטלפון ומסמן פוסט חשוד",
      "חושפים מידע רפואי כוזב ברשתות",
      "ברשתות החברתיות מתפשט מידע רפואי שגוי, והוא מסכן את בריאות הציבור.",
      "מערכת בינה מלאכותית שמזהה מידע רפואי כוזב בפוסטים ברשתות החברתיות.",
      ["מודלי שפה", "בריאות הציבור", "רשתות חברתיות"], "שרה מנגיסטו, מישל זלבסקי", MED_HIT_25S),
    P("bait-buster", "language", "Bait Buster", "../posters/bait-buster.jpg",
      "זכוכית מגדלת חושפת קרס דיג שמסתתר מאחורי כותרת בטלפון",
      "תופסים כותרות שמנסות לעבוד עליכם",
      "כותרת מפתה גורמת ללחוץ, והכתבה לא תמיד מקיימת את מה שהבטיחה.",
      "מערכת שמזהה כותרות מטעות (Clickbait) ומסבירה בשקיפות למה הכותרת מטעה, בעזרת מודל שפה.",
      ["מודלי שפה", "חדשות", "זיהוי הטעיה"], "אביב אלבז, ליהי נופר, תומר פורטל", LLM_HIT_25S),
    P("contradiction-aware-legal-graph-rag", "language", "Legal Graph RAG", "hit-cs/llmhit-cs-2026s/legal_rag.png",
      "מאזני צדק מתחת לרשת של מסמכים מחוברים",
      "עוזר משפטי ששומע את שני הצדדים",
      "בתיק משפטי לכל צד יש גרסה משלו, ותשובה טובה צריכה להציג את שתיהן.",
      "מערכת בינה מלאכותית שבודקת את מסמכי התיק לפני שהיא עונה ומסמנת במפורש טענות סותרות, כדי לתת תשובות מאוזנות ונאמנות יותר.",
      ["מודלי שפה", "משפטים", "חיפוש חכם במסמכים"], "סבטלנה גבריס, ולדה סביצקי", LLM_HIT_26S),
    P("sbar-handover-completeness", "language", "SBAR Check", "hit-dh/llm-hit-dh-2026s/sbar.png",
      "צוות רפואי עומד ליד מסך עם רשומות מטופלים",
      "שום פרט לא הולך לאיבוד בחילופי משמרת",
      "בחילופי משמרת בבית החולים, מידע חסר על מטופל יכול להוביל לטעות.",
      "מערכת שקוראת את סיכומי מסירת המשמרת של הצוות הרפואי ומזהה מידע חסר או לא מפורט מספיק.",
      ["מודלי שפה", "רפואה", "בטיחות מטופלים"], "עילאי סבח, מריה אלכסיינקו", MED_HIT_26S),
]

# Code repository per poster (from the student projects data).
REPOS = {
    "stormvision": [
        "GitHub",
        "https://github.com/Tomeratia/StormVision"
    ],
    "solarscout": [
        "GitHub",
        "https://github.com/davidlevinwork/SolarScout"
    ],
    "lazyspondai": [
        "GitHub",
        "https://github.com/Amityst12/NLP-IntentClassification"
    ],
    "swellsight": [
        "GitHub",
        "https://github.com/ShalevAtsis/SwellSight"
    ],
    "biochem-cropshield": [
        "GitHub",
        "https://github.com/adirboccara/Plant-AI-Doctor"
    ],
    "helmetguard": [
        "GitHub",
        "https://github.com/danku2001/GenAI-Project"
    ],
    "childsafe-vision": [
        "GitHub",
        "https://github.com/dah4ik/GenAI-Project"
    ],
    "clearsight-adas": [
        "GitHub",
        "https://github.com/yuvalrubinil/Robust-ADAS-Synthetic-Augmentation"
    ],
    "runwayguard-vision": [
        "GitHub",
        "https://github.com/YuriMatyash/Runway_Foreign_Object_Detection-GenAI"
    ],
    "screenline-inspector": [
        "GitHub",
        "https://github.com/SuperCowPrime/TV-defect-detection"
    ],
    "parkspot-adas": [
        "GitHub",
        "https://github.com/Lioryanwo/ParkScope"
    ],
    "proheadshot-iq": [
        "GitHub",
        "https://github.com/Daniel-Ziv/Gen-AI"
    ],
    "dermavision-ai": [
        "GitHub",
        "https://github.com/Reut31/GlowAI"
    ],
    "poseai-trainer": [
        "GitHub",
        "https://github.com/rotempasharel1/PoseAI_Trainer"
    ],
    "sneakerauth-vision": [
        "GitHub",
        "https://github.com/DaniGorodnitskiy/Detecting-Fake-Branded-Footwear"
    ],
    "sameroom": [
        "GitHub",
        "https://github.com/ArkadiDoktor/RooMatch"
    ],
    "drum-source-separation": [
        "GitHub",
        "https://github.com/baruchtomer/drum-source-separation-synthetic-data"
    ],
    "human-detection-in-fire-environments": [
        "GitLab",
        "https://gitlab.com/shai.rabkin/gen_ai_course"
    ],
    "platestatenet": [
        "GitHub",
        "https://github.com/AvitalSkop/PlateStateNet"
    ],
    "accessscan": [
        "GitHub",
        "https://github.com/Yaelreina/AccessScan2"
    ],
    "home-fall-hazard-classification": [
        "GitHub",
        "https://github.com/aviroshkovan4/fall-hazard-genai"
    ],
    "drone-identification": [
        "GitHub",
        "https://github.com/michallaufer/Synthetic-Stress-Testing-for-Skyborne-Drone-Identification"
    ],
    "skyler": [
        "GitHub",
        "https://github.com/AdiCohen1011/skyler"
    ],
    "smart-interview": [
        "GitHub",
        "https://github.com/Daniel23sh/NLP_Course"
    ],
    "medalert": [
        "GitHub",
        "https://github.com/nofarGIT1/medalert-llm-ems-voice-ed-classification"
    ],
    "sea-alert": [
        "GitHub",
        "https://github.com/Tomeratia/SeaAlert"
    ],
    "medtruth": [
        "GitHub",
        "https://github.com/saramangistu/med-misinfo-detection/tree/main"
    ],
    "bait-buster": [
        "GitHub",
        "https://github.com/nlp-hit-2025/clickbait"
    ],
    "contradiction-aware-legal-graph-rag": [
        "GitHub",
        "https://github.com/LanaGavris/N.L.P-Project.git"
    ],
    "sbar-handover-completeness": [
        "GitHub",
        "https://github.com/ilay620/SBAR-Project"
    ]
}

TEMPLATE = """<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{headline}</title>
<meta name="description" content="{hook}">
<meta property="og:title" content="{headline}">
<meta property="og:description" content="{hook}">
<meta property="og:image" content="{image}">
<link rel="icon" type="image/png" sizes="32x32" href="../../favicon-32x32.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Heebo:wght@700;800&family=Assistant:wght@400;600;700&display=swap" rel="stylesheet">
<style>
  :root {{ --accent: {accent}; --soft: {soft}; --deep: {deep}; --ink: #17202b; --muted: #4d5763; }}
  * {{ box-sizing: border-box; }}
  html, body {{ margin: 0; }}
  body {{
    min-height: 100vh; min-height: 100dvh;
    display: grid; place-items: center;
    padding: 16px;
    background: radial-gradient(120% 80% at 100% 0%, var(--soft), #f6f5f1 60%);
    color: var(--ink);
    font-family: "Assistant", "Segoe UI", Arial, sans-serif;
  }}
  .poster {{
    width: 100%; max-width: 460px;
    background: #fff; border-radius: 22px; overflow: hidden;
    box-shadow: 0 18px 50px rgba(23, 32, 43, 0.14);
  }}
  .poster__media {{ margin: 0; aspect-ratio: 16 / 10; background: var(--soft); }}
  .poster__media img {{ display: block; width: 100%; height: 100%; object-fit: cover; }}
  .poster__body {{ padding: 18px 20px 20px; display: grid; gap: 12px; }}
  .poster__name {{
    justify-self: start; direction: ltr;
    padding: 4px 10px; border-radius: 999px;
    background: var(--soft); color: var(--deep);
    font: 700 0.8rem/1 "Assistant", sans-serif; letter-spacing: 0.02em;
  }}
  h1 {{
    margin: 0; font: 800 clamp(1.55rem, 6.6vw, 2rem)/1.15 "Heebo", "Assistant", sans-serif;
    color: var(--ink);
  }}
  .poster__hook {{ margin: 0; font-size: 1.08rem; line-height: 1.45; color: var(--muted); }}
  .poster__built {{ margin: 0; font-size: 1.02rem; line-height: 1.5; }}
  .poster__built strong {{ color: var(--deep); }}
  .poster__tags {{ display: flex; flex-wrap: wrap; gap: 6px; margin: 0; padding: 0; list-style: none; }}
  .poster__tags li {{
    padding: 5px 11px; border-radius: 999px;
    border: 1px solid color-mix(in srgb, var(--accent) 35%, transparent);
    color: var(--deep); font-weight: 700; font-size: 0.88rem;
  }}
  .poster__credit {{ margin: 0; font-size: 0.9rem; line-height: 1.45; color: var(--muted); border-top: 1px solid #ececea; padding-top: 10px; }}
  .poster__credit b {{ color: var(--ink); font-weight: 700; }}
  .poster__cta {{
    display: block; text-align: center; text-decoration: none;
    padding: 13px 16px; border-radius: 14px;
    background: var(--accent); color: #fff;
    font: 800 1.02rem/1.25 "Heebo", "Assistant", sans-serif;
  }}
  .poster__cta:hover, .poster__cta:focus-visible {{ background: var(--deep); }}
  .poster__foot {{ text-align: center; font-size: 0.8rem; color: var(--muted); }}
  .poster__foot a {{ color: inherit; }}
  .poster__repo {{ color: var(--deep); font-weight: 700; }}
</style>
</head>
<body>
  <article class="poster">
    <figure class="poster__media"><img src="{image}" alt="{image_alt}"></figure>
    <div class="poster__body">
      <span class="poster__name">{name}</span>
      <h1>{headline}</h1>
      <p class="poster__hook">{hook}</p>
      <p class="poster__built"><strong>מה הם בנו:</strong> {built}</p>
      <ul class="poster__tags">{tags}</ul>
      <p class="poster__credit">בנו את הפרויקט: <b>{students}</b><br>{course}, {where}<br>מרצה: <b>ד"ר אלכסנדר (סשה) אפארצין</b><br><a class="poster__repo" href="{repo_url}" target="_blank" rel="noopener">{repo_label}</a></p>
      <div class="poster__foot">Hands-On AI Science · <a href="../hands-on-ai-science-courses-student-projects-he.html">עוד פרויקטים של סטודנטים</a></div>
    </div>
  </article>
</body>
</html>
"""


def build(p):
    track = TRACKS[p["track"]]
    esc = {k: html.escape(v, quote=True) for k, v in p.items() if isinstance(v, str)}
    tags = "".join(f"<li>{html.escape(t)}</li>" for t in p["tags"])
    kind, url = REPOS[p["slug"]]
    return TEMPLATE.format(tags=tags, repo_url=html.escape(url, quote=True), repo_label="קוד הפרויקט ב-<bdi>" + kind + "</bdi>", accent=track["accent"], soft=track["soft"], deep=track["deep"],
                           course_href=track["course_href"], **esc)


INDEX = """<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>מה סטודנטים בונים בקורסי הבינה המלאכותית</title>
<meta name="description" content="פרויקטים של סטודנטים בקורסי Hands-On AI Science, בשפה פשוטה.">
<link rel="icon" type="image/png" sizes="32x32" href="../../favicon-32x32.png">
<link href="https://fonts.googleapis.com/css2?family=Heebo:wght@700;800&family=Assistant:wght@400;600;700&display=swap" rel="stylesheet">
<style>
  * {{ box-sizing: border-box; }}
  body {{ margin: 0; padding: 24px 16px 40px; background: #f6f5f1; color: #17202b; font-family: "Assistant", "Segoe UI", Arial, sans-serif; }}
  header {{ max-width: 1100px; margin: 0 auto 20px; }}
  h1 {{ margin: 0 0 6px; font: 800 clamp(1.6rem, 5vw, 2.3rem)/1.15 "Heebo", sans-serif; }}
  header p {{ margin: 0; color: #4d5763; font-size: 1.05rem; }}
  .grid {{ max-width: 1100px; margin: 0 auto; display: grid; grid-template-columns: repeat(auto-fill, minmax(240px, 1fr)); gap: 14px; }}
  .tile {{ display: block; background: #fff; border-radius: 16px; overflow: hidden; text-decoration: none; color: inherit; box-shadow: 0 8px 22px rgba(23,32,43,0.08); }}
  .tile img {{ display: block; width: 100%; aspect-ratio: 16 / 10; object-fit: cover; }}
  .tile span {{ display: block; padding: 10px 12px 12px; font: 700 1.02rem/1.3 "Heebo", sans-serif; }}
  .tile:hover span, .tile:focus-visible span {{ color: #0f766e; }}
  footer {{ max-width: 1100px; margin: 22px auto 0; font-size: 0.9rem; color: #4d5763; }}
  footer a {{ color: inherit; }}
</style>
</head>
<body>
  <header>
    <h1>מה סטודנטים בונים בקורסי הבינה המלאכותית</h1>
    <p>פרויקטים אמיתיים מהקורסים של ד"ר אלכסנדר (סשה) אפארצין, בשפה פשוטה.</p>
  </header>
  <main class="grid">{tiles}</main>
  <footer>Hands-On AI Science · <a href="../hands-on-ai-science-courses-student-projects-he.html">כל הפרויקטים של הסטודנטים</a></footer>
</body>
</html>
"""


def build_index():
    tiles = "".join(
        f'<a class="tile" href="./{p["slug"]}.html"><img src="{html.escape(p["image"])}" alt="" loading="lazy"><span>{html.escape(p["headline"])}</span></a>'
        for p in POSTERS)
    path = os.path.join(OUT, "index.html")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(INDEX.format(tiles=tiles))
    print("wrote", os.path.relpath(path, ROOT))


def main():
    os.makedirs(OUT, exist_ok=True)
    for p in POSTERS:
        text = build(p)
        assert "—" not in text and "–" not in text and "--" not in text.split("<style>")[0]
        path = os.path.join(OUT, p["slug"] + ".html")
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
        print("wrote", os.path.relpath(path, ROOT))
    build_index()


if __name__ == "__main__":
    main()
