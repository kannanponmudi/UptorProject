def map_icd9_to_category(code):
    """
    Map ICD-9 diagnosis codes to general disease categories.
    """
    try:
        code = float(code)
    except:
        return 'Unknown'

    if 390 <= code <= 459 or code == 785:
        return 'Circulatory'
    elif 460 <= code <= 519 or code == 786:
        return 'Respiratory'
    elif 520 <= code <= 579 or code == 787:
        return 'Digestive'
    elif 250 <= code < 251:
        return 'Diabetes'
    elif 800 <= code <= 999:
        return 'Injury'
    elif 710 <= code <= 739:
        return 'Musculoskeletal'
    elif 580 <= code <= 629 or code == 788:
        return 'Genitourinary'
    elif 140 <= code <= 239:
        return 'Neoplasms'
    elif 240 <= code <= 279:
        return 'Endocrine'
    elif 280 <= code <= 289:
        return 'Blood'
    elif 290 <= code <= 319:
        return 'Mental'
    elif 320 <= code <= 389:
        return 'Nervous'
    else:
        return 'Other'
