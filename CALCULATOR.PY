
def calc_line_total(price, qty):
    return round(price * qty,2)

def calc_gst(amount, gst_percent):
    return round(amount * gst_percent / 100.0,2)

def calc_total(subtotal, gst, discount=0.0):
    return round(subtotal + gst - discount,2)
