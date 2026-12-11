import variable

def save_score():
    # Enregistre le score du niveau seulement s'il bat le record
    level = variable.current_level
    old = variable.best_scores.get(level)

    if old is None or variable.moves < old:
        variable.best_scores[level] = variable.moves
        variable.new_record = True

        file = open(variable.SCORE_FILE, "w")

        for number in variable.best_scores:
            file.write(str(number) + ";" + str(variable.best_scores[number]) + "\n")

        file.close()
