"""Files of one email can stand under different clocks: universal time, Florida or New York time, no shift at all, another zone. All these clocks differ by whole hours.
possible_copy() says whether a minute can be the copy of a mail in a set of minutes: same minute of the hour, or the one after it, at any whole hour up to 14 away, whatever the subject."""
def possible_copy(m,others,hours=range(-14,15)):
    return any((m+60*h-e) in others for h in hours for e in(0,1))
