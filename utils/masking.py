import re


def mask_email(email):

    name, domain = email.split("@")

    return name[:2] + "****@" + domain


def mask_phone(phone):

    phone = re.sub(r"\D", "", phone)

    return "******" + phone[-4:]


def mask_pan(pan):

    return pan[:3] + "*****" + pan[-2:]


def mask_aadhaar(aadhaar):

    digits = re.sub(r"\D", "", aadhaar)

    return "XXXX XXXX " + digits[-4:]


def mask_bank(account):

    digits = re.sub(r"\D", "", account)

    return "XXXXXXXX" + digits[-4:]


def mask_api(api):

    return api[:8] + "********"


def mask_password(password):

    return "********"