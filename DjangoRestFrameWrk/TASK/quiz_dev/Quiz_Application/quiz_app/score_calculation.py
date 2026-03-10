def calculate_score(attempt):

    score = 0

    for answer in attempt.responses.all():
        
        question = answer.question

        correct_ids = set(
            question.choices.filter(is_correct=True)
            .values_list('id', flat=True)
        )

        selected_ids = set(
            answer.selected_choices.values_list('id', flat=True)
        )

        if selected_ids == correct_ids:
            
            score += question.points

    return score 