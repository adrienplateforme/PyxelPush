import etat

def is_won():
    for target in etat.targets:
        if target not in etat.boxes:
            return False
    return True
