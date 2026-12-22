"""The time behind the Sent or Date label of an email. AM, PM and the zone are read only right behind the FIRST time, never from a quoted line further down."""
FIRST=r"(?s)^.*?\d{1,2}:\d\d(?::\d\d)?"
def time_sql(a):
    """hm, ap and tz as columns, a is the text behind the label"""
    return (rf"regexp_extract({a},'(\d{{1,2}}:\d\d(?::\d\d)?)',1) hm,upper(regexp_extract({a},'{FIRST}(?:\s*([AaPp])\.?[Mm])?',1)) ap,"
            rf"regexp_extract({a},'{FIRST}(?:\s*[AaPp]\.?[Mm]\.?)?(?:\s*\(?(?:UTC|GMT)?\s*([+-]\d\d:?\d\d|Z\b|UTC|GMT|E[SD]T))?',1) tz")
