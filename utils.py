from datetime import datetime, timedelta

def greg_to_hijri(g_date):
    """
    Converts Gregorian date to Hijri date using a tabular arithmetic method.
    This is an approximation and might differ by 1-2 days from moon sighting.
    """
    JD = int((1461 * (g_date.year + 4800 + (g_date.month - 14) // 12)) // 4 +
             (367 * (g_date.month - 2 - 12 * ((g_date.month - 14) // 12))) // 12 -
             (3 * ((g_date.year + 4900 + (g_date.month - 14) // 12) // 100)) // 4 +
             g_date.day - 32075)

    l = JD - 1948440 + 10632
    n = (l - 1) // 10631
    l = l - 10631 * n + 354
    j = (int((10985 * l) // 371)) // 30
    l = l - (int((30 * j) // 10985)) * 371 // 30 + 1  # This is the day
    m = (int((5 * j) // 159)) + 1 # month
    y = (int(30 * n) + j - 30) + 1 # year (adjustment might be needed)
    
    # Correction for tabular method to match roughly with standard observation
    return y, m, int(l)

def get_current_dates(offset_days=0):
    """
    Returns a dictionary containing current Gregorian and Hijri date details.
    offset_days: Number of days to add/subtract from today (for navigation).
    """
    today = datetime.now() + timedelta(days=offset_days)
    
    # Gregorian Date
    g_day = today.day
    g_month = today.month
    g_year = today.year
    # Arabic Month Names for Gregorian
    g_months_ar = [
        "يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو",
        "يوليو", "أغسطس", "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر"
    ]
    g_month_name = g_months_ar[g_month - 1]
    
    # Day Name in Arabic
    days_ar = {
        "Saturday": "السبت", "Sunday": "الأحد", "Monday": "الاثنين",
        "Tuesday": "الثلاثاء", "Wednesday": "الأربعاء", "Thursday": "الخميس",
        "Friday": "الجمعة"
    }
    day_name_en = today.strftime("%A")
    day_name_ar = days_ar.get(day_name_en, day_name_en)

    # Hijri Date (Manual Calculation)
    h_year, h_month, h_day = greg_to_hijri(today)
    
    hijri_months_ar = [
        "محرم", "صفر", "ربيع الأول", "ربيع الآخر",
        "جمادى الأولى", "جمادى الآخرة", "رجب", "شعبان",
        "رمضان", "شوال", "ذو القعدة", "ذو الحجة"
    ]
    h_month_name = hijri_months_ar[h_month - 1] if 1 <= h_month <= 12 else str(h_month)

    return {
        "g_day": g_day,
        "g_month": g_month,
        "g_month_name": g_month_name,
        "g_year": g_year,
        "h_day": h_day,
        "h_month": h_month,
        "h_month_name": h_month_name,
        "h_year": h_year,
        "day_name": day_name_ar
    }
