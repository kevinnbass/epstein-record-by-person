"""One clock for all copies of an email. AM and PM go to 24 hours, zones to UTC (a time without a zone is read as UTC), seconds are rounded to the minute, as some of the exports do.
tk is that minute, k the subject, or the first 30 letters of the body where no subject can be read."""
def clock(t):
    return rf"""with a as (select *,case when ap='P' and hh<12 then hh+12 when ap='A' and hh=12 then 0 else hh end h24,
case when tz in('EDT','-0400','-04:00') then 4 when tz in('EST','-0500','-05:00') then 5 when regexp_matches(tz,'^[+-]\d\d:?\d\d$') then -(try_cast(replace(tz,':','') as int)//100) else 0 end ofs from {t}),
b as (select *,coalesce(strftime(date_trunc('minute',dt::timestamp+to_seconds((h24+ofs)*3600+mi*60+coalesce(se,0)+case when se is not null then 30 else 0 end)),'%Y%m%d%H%M'),'d'||strftime(dt,'%Y%m%d')) tk from a)
select *,case when sk<>'' then sk else '#'||b30 end k from b"""
