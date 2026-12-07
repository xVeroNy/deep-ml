def chance_sick(base_rate, catch_rate, false_alarm_rate):
    # base_rate: share of people who have the disease
    # catch_rate: chance a sick person tests positive
    # false_alarm_rate: chance a healthy person tests positive
    # someone tested positive: return the chance they are sick
    healthy = 1 - base_rate
    sick_positive = base_rate * catch_rate
    healthy_positive = healthy * false_alarm_rate
    positive  = healthy_positive + sick_positive
    p_positive = sick_positive / positive
    return p_positive
