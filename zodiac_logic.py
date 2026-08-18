def get_zodiac_sign(day, month):
    if month == 12:
        return 'Sagittarius' if (day < 22) else 'Capricorn'
    elif month == 1:
        return 'Capricorn' if (day < 20) else 'Aquarius'
    elif month == 2:
        return 'Aquarius' if (day < 19) else 'Pisces'
    elif month == 3:
        return 'Pisces' if (day < 21) else 'Aries'
    elif month == 4:
        return 'Aries' if (day < 20) else 'Taurus'
    elif month == 5:
        return 'Taurus' if (day < 21) else 'Gemini'
    elif month == 6:
        return 'Gemini' if (day < 21) else 'Cancer'
    elif month == 7:
        return 'Cancer' if (day < 23) else 'Leo'
    elif month == 8:
        return 'Leo' if (day < 23) else 'Virgo'
    elif month == 9:
        return 'Virgo' if (day < 23) else 'Libra'
    elif month == 10:
        return 'Libra' if (day < 23) else 'Scorpio'
    elif month == 11:
        return 'Scorpio' if (day < 22) else 'Sagittarius'
    return None

zodiac_characteristics = {
    'Aries': {
        'element': 'Fire',
        'ruling_planet': 'Mars',
        'description': 'Aries is the pioneer of the zodiac, charging ahead with unbridled passion and courage. You possess a natural leadership ability and a competitive spirit that drives you to achieve your goals.',
        'symbol': '♈',
        'strengths': 'Courageous, determined, confident, enthusiastic',
        'weaknesses': 'Impatient, moody, short-tempered, impulsive',
        'lucky_color': 'Red',
        'lucky_numbers': '1, 8, 17',
        'compatibility': 'Leo, Sagittarius'
    },
    'Taurus': {
        'element': 'Earth',
        'ruling_planet': 'Venus',
        'description': 'Grounded and reliable, Taurus seeks stability and comfort. You appreciate the finer things in life and are incredibly loyal to those you care about. Your perseverance is unmatched.',
        'symbol': '♉',
        'strengths': 'Reliable, patient, practical, devoted, responsible',
        'weaknesses': 'Stubborn, possessive, uncompromising',
        'lucky_color': 'Green, Pink',
        'lucky_numbers': '2, 6, 9, 12, 24',
        'compatibility': 'Virgo, Capricorn'
    },
    'Gemini': {
        'element': 'Air',
        'ruling_planet': 'Mercury',
        'description': 'Quick-witted and highly intellectual, Gemini is driven by a deep curiosity about the world. You are a brilliant communicator and easily adapt to any situation or social circle.',
        'symbol': '♊',
        'strengths': 'Gentle, affectionate, curious, adaptable',
        'weaknesses': 'Nervous, inconsistent, indecisive',
        'lucky_color': 'Light-Green, Yellow',
        'lucky_numbers': '5, 7, 14, 23',
        'compatibility': 'Libra, Aquarius'
    },
    'Cancer': {
        'element': 'Water',
        'ruling_planet': 'Moon',
        'description': 'Deeply intuitive and emotional, Cancer is the caregiver of the zodiac. You form strong, enduring bonds with family and friends and possess a rich, creative inner life.',
        'symbol': '♋',
        'strengths': 'Tenacious, highly imaginative, loyal, emotional',
        'weaknesses': 'Moody, pessimistic, suspicious, insecure',
        'lucky_color': 'White',
        'lucky_numbers': '2, 3, 15, 20',
        'compatibility': 'Scorpio, Pisces'
    },
    'Leo': {
        'element': 'Fire',
        'ruling_planet': 'Sun',
        'description': 'Bold, theatrical, and fiercely loyal, Leo naturally commands the spotlight. You have a warm, generous heart and approach life with vibrant enthusiasm and natural authority.',
        'symbol': '♌',
        'strengths': 'Creative, passionate, generous, warm-hearted',
        'weaknesses': 'Arrogant, stubborn, self-centered, inflexible',
        'lucky_color': 'Gold, Yellow, Orange',
        'lucky_numbers': '1, 3, 10, 19',
        'compatibility': 'Aries, Sagittarius'
    },
    'Virgo': {
        'element': 'Earth',
        'ruling_planet': 'Mercury',
        'description': 'Logical, practical, and systematic in your approach to life. Virgo has a keen eye for detail and a deep desire to help others improve. You are the ultimate perfectionist.',
        'symbol': '♍',
        'strengths': 'Loyal, analytical, kind, hardworking, practical',
        'weaknesses': 'Shyness, worry, overly critical of self and others',
        'lucky_color': 'Grey, Beige, Pale-Yellow',
        'lucky_numbers': '5, 14, 15, 23, 32',
        'compatibility': 'Taurus, Capricorn'
    },
    'Libra': {
        'element': 'Air',
        'ruling_planet': 'Venus',
        'description': 'Libra seeks harmony, balance, and beauty in all things. You are a natural peacemaker with exceptional social skills and a deep appreciation for art and intellectual conversation.',
        'symbol': '♎',
        'strengths': 'Cooperative, diplomatic, gracious, fair-minded',
        'weaknesses': 'Indecisive, avoids confrontations, will carry a grudge',
        'lucky_color': 'Pink, Green',
        'lucky_numbers': '4, 6, 13, 15, 24',
        'compatibility': 'Gemini, Aquarius'
    },
    'Scorpio': {
        'element': 'Water',
        'ruling_planet': 'Pluto, Mars',
        'description': 'Intense, passionate, and incredibly perceptive. Scorpio navigates the depths of the human experience. You are fiercely independent and fiercely protective of your loved ones.',
        'symbol': '♏',
        'strengths': 'Resourceful, powerful, brave, passionate',
        'weaknesses': 'Distrusting, jealous, secretive, violent',
        'lucky_color': 'Scarlet, Red, Rust',
        'lucky_numbers': '8, 11, 18, 22',
        'compatibility': 'Cancer, Pisces'
    },
    'Sagittarius': {
        'element': 'Fire',
        'ruling_planet': 'Jupiter',
        'description': 'The eternal wanderer and seeker of truth. Sagittarius thrives on freedom, adventure, and philosophical exploration. Your optimism and humor are infectious to those around you.',
        'symbol': '♐',
        'strengths': 'Generous, idealistic, great sense of humor',
        'weaknesses': 'Promises more than can deliver, very impatient',
        'lucky_color': 'Blue',
        'lucky_numbers': '3, 7, 9, 12, 21',
        'compatibility': 'Aries, Leo'
    },
    'Capricorn': {
        'element': 'Earth',
        'ruling_planet': 'Saturn',
        'description': 'Ambitious, disciplined, and remarkably resilient. Capricorn is the master builder of the zodiac. You have an incredible capacity for hard work and long-term planning.',
        'symbol': '♑',
        'strengths': 'Responsible, disciplined, self-control, good managers',
        'weaknesses': 'Know-it-all, unforgiving, condescending, expecting the worst',
        'lucky_color': 'Brown, Black',
        'lucky_numbers': '4, 8, 13, 22',
        'compatibility': 'Taurus, Virgo'
    },
    'Aquarius': {
        'element': 'Air',
        'ruling_planet': 'Uranus, Saturn',
        'description': 'Innovative, progressive, and shamelessly eccentric. Aquarius is the visionary of the zodiac. You are deeply committed to social justice and envisioning a better future for humanity.',
        'symbol': '♒',
        'strengths': 'Progressive, original, independent, humanitarian',
        'weaknesses': 'Runs from emotional expression, temperamental, uncompromising',
        'lucky_color': 'Light-Blue, Silver',
        'lucky_numbers': '4, 7, 11, 22, 29',
        'compatibility': 'Gemini, Libra'
    },
    'Pisces': {
        'element': 'Water',
        'ruling_planet': 'Neptune, Jupiter',
        'description': 'Deeply empathetic, artistic, and deeply connected to the unseen world. Pisces absorbs the emotions of their surroundings and possesses profound spiritual wisdom.',
        'symbol': '♓',
        'strengths': 'Compassionate, artistic, intuitive, gentle, wise',
        'weaknesses': 'Fearful, overly trusting, sad, desire to escape reality',
        'lucky_color': 'Mauve, Lilac, Purple, Sea-green',
        'lucky_numbers': '3, 9, 12, 15, 18, 24',
        'compatibility': 'Cancer, Scorpio'
    }
}

def get_zodiac_info(day, month):
    sign = get_zodiac_sign(day, month)
    if not sign:
        return None
    info = zodiac_characteristics.get(sign, {}).copy()
    info['name'] = sign
    return info
