import random,os
def random_fact():
    facts = []
    fact = random.choice(facts)
    return fact

def picture_sender():
    photoes = os.listdir("images")
    photo = random.choice(photoes)
    return photo