################################################################################################
# This program contains methods for getting questions from the database.
# Date: 7/4/2026
################################################################################################
import connection_db

# This method gets the categories for a given fandom from the database. This method is intended to only be called by
# the pullQuestionList method.
# Pre-Conditions:  cursor           - database cursor
# #                targetCategories - target categories
# Post-Conditions: results - tuple containing categories for given fandom
# Author: Michael Ely
# Date: 7/4/2026
def get_categories(cursor, targetValue):
    query = "SELECT category_id, name FROM categories WHERE fandom = %s"
    cursor.execute(query, (targetValue,))
    results = cursor.fetchall()
    row_ids = [row[0] for row in results]
    categories = [row[1] for row in results]
    #    print("Matching Row IDs:", row_ids)
    #    print("Matching Categories:", categories)
    return results

# This method gets the questions for a given set of categories from the database. This method is intended to only be
# called by the pullQuestionList method.
# Pre-Conditions:  cursor           - database cursor
# #                targetCategories - target categories
# Post-Conditions: results - array containing question tuples for given categories
# Author: Michael Ely
# Date: 7/4/2026
def get_questions(cursor, targetCategories):
    placeholders = ', '.join(['%s'] * len(targetCategories))
    query = "SELECT categories.name AS categories, questions.question_text, questions.answer_text, " \
            "questions.incorrect_answer_1, questions.incorrect_answer_2, questions.score_value FROM questions INNER " \
            "JOIN categories ON questions.category_id = categories.category_id WHERE questions.category_id IN ({})" \
        .format(placeholders)
    cursor.execute(query, tuple(targetCategories))
    results = cursor.fetchall()
    #    print("Matching Row IDs:", results)
    return results

# This method gets the questions associated with a specific fandom. The questions are returned as an array of tuples.
# Each tuple contains the following elements:
# Tuple Elements: (Category, Question, Answer, Incorrect Answer 1, Incorrect Answer 2, Score Value)
#
# Pre-Conditions:  target_fandom - the target fandom
# Post-Conditions: results - array containing question tuples for given fandom
# Author: Michael Ely
# Date: 7/4/2026
def pull_question_list(target_fandom):
    connection, cursor = connection_db.connectDatabase()
    if cursor != None:
        categoryResults = get_categories(cursor, target_fandom)
        category_ids = [categoryid[0] for categoryid in categoryResults]
        questionResults = get_questions(cursor, category_ids)
        connection_db.disconnectDatabase()
    else:
        print(f"Could not retreive database request! Returning local test data.")
        questionResults = [('Spells', 'What is the incantation for the Levitation Charm?', 'Wingardium Leviosa',
                            'Avada Kedavra', 'Accio', 200), (
                           'Spells', 'Which Unforgivable Curse is known as the Killing Curse?', 'Avada Kedavra',
                           'Wingardium Leviosa', 'Expecto Patronum', 400), (
                           'Spells', 'What spell is used to summon objects to the caster?', 'Accio', 'Reparo',
                           'Expecto Patronum', 600), (
                           'Spells', 'Which spell produces a blinding flash of light to repel Dementors?',
                           'Expecto Patronum', 'Petrificus Totalus', 'Avada Kedavra', 800), (
                           'Spells', 'What spell is used to mend broken objects, such as glasses?', 'Reparo',
                           'Wingardium Leviosa', 'Accio', 1000), ('Students',
                                                                  "Which Slytherin student was Harry Potter's main rival during his time at Hogwarts?",
                                                                  'Draco Malfoy', 'Vincent Crabbe', 'Gregory Goyle',
                                                                  200), ('Students',
                                                                         'Which Hufflepuff student was selected alongside Harry to compete in the Triwizard Tournament?',
                                                                         'Cedric Diggory', 'Neville Longbottom',
                                                                         'Katie Bell', 400), ('Students',
                                                                                              'Which student was sorted into Gryffindor but initially considered for Ravenclaw due to her high intelligence?',
                                                                                              'Hermione Granger',
                                                                                              'Cedric Diggory',
                                                                                              'Draco Malfoy', 600), (
                           'Students',
                           "What is the name of Ron Weasley's younger sister who was possessed by Tom Riddle's diary in her first year?",
                           'Ginny Weasley', 'Cho Chang', 'Hermione Granger', 800), ('Students',
                                                                                    'Which Ravenclaw student served as the seeker for her house team and later dated Harry?',
                                                                                    'Cho Chang', 'Hermione Granger',
                                                                                    'Luna Lovegood', 1000), (
                           'Potions', 'What is the name of the potion that grants the drinker good luck?',
                           'Felix Felicis', 'Skele-Gro', 'Veritaserum', 200), ('Potions',
                                                                               'What potion allows a human to take on the physical appearance of another person?',
                                                                               'Polyjuice Potion', 'Veritaserum',
                                                                               'Wolfsbane Potion', 400), ('Potions',
                                                                                                          'What potion is used to rapidly regrow bones, which Harry had to drink after losing the bones in his arm?',
                                                                                                          'Skele-Gro',
                                                                                                          'Polyjuice Potion',
                                                                                                          'Veritaserum',
                                                                                                          600), (
                           'Potions',
                           'What is the name of the potion complexly brewed by Severus Snape to help Remus Lupin retain his sanity during full moons?',
                           'Wolfsbane Potion', 'Skele-Gro', 'Veritaserum', 800), ('Potions',
                                                                                  'What ingredient found in the stomach of a goat acts as an antidote to most poisons?',
                                                                                  'Bezoar', 'Amortentia',
                                                                                  'Wolfsbane Potion', 1000), (
                           'Villians', "What was Lord Voldemort's original name before he became a Dark Lord?",
                           'Tom Marvolo Riddle', 'Fenrir Greyback', 'Amycus Carrow', 200), ('Villians',
                                                                                            "Which sadistic Death Eater tortured Neville Longbottom's parents into insanity?",
                                                                                            'Bellatrix Lestrange',
                                                                                            'Lucius Malfoy',
                                                                                            'Barty Crouch Jr.', 400), (
                           'Villians',
                           'What is the name of the cruel Ministry official who forced Harry to write lines with a Blood Quill?',
                           'Dolores Umbridge', 'Walden Macnair', 'Lucius Malfoy', 600), ('Villians',
                                                                                         "Who disguised himself as Mad-Eye Moody using Polyjuice Potion throughout Harry's fourth year?",
                                                                                         'Barty Crouch Jr.',
                                                                                         'Peter Pettigrew',
                                                                                         'Amycus Carrow', 800), (
                           'Villians',
                           "What is the name of Draco Malfoy's father, who planted Tom Riddle's diary on Ginny Weasley?",
                           'Lucius Malfoy', 'Barty Crouch Jr.', 'Peter Pettigrew', 1000),
                           ('Quidditch', 'How many players are on a standard Quidditch team?', '7', '10', '3', 200), (
                           'Quidditch', 'What is the golden ball with wings used in a game of Quidditch?',
                           'Golden Snitch', 'Bludger', 'Soccer Ball', 400), (
                           'Quidditch', 'How many points is catching the Golden Snitch worth?', '150', '100', '50',
                           600), (
                           'Quidditch', 'What position did Harry Potter play for Gryffindor?', 'Seeker', 'Keeper',
                           'Catcher', 800), (
                           'Quidditch', "Who replaced Oliver Wood as the Gryffindor Keeper in Harry's fifth year?",
                           'Ron Weasley', 'Marcus Flint', 'Viktor Krum', 1000), (
                           'Teachers', 'Who was the Headmaster of Hogwarts when Harry first enrolled in the school?',
                           'Albus Dumbledore', 'Professor Gilderoy Lockhart', 'Professor Minerva McGonagall', 200), (
                           'Teachers',
                           'Which professor taught Transfiguration and served as the Head of Gryffindor House?',
                           'Professor Minerva McGonagall', 'Professor Severus Snape', 'Albus Dumbledore', 400), (
                           'Teachers', 'Who was the long-time Potions Master and Head of Slytherin House?',
                           'Professor Severus Snape', 'Professor Remus Lupin', 'Professor Minerva McGonagall', 600), (
                           'Teachers',
                           "Who taught Defense Against the Dark Arts during Harry's third year and was secretly a werewolf?",
                           'Professor Remus Lupin', 'Professor Gilderoy Lockhart', 'Professor Pomona Sprout', 800), (
                           'Teachers',
                           "Which Defense Against the Dark Arts teacher was obsessed with his own fame and authored books like 'Magical Me'?",
                           'Professor Gilderoy Lockhart', 'Professor Pomona Sprout', 'Professor Severus Snape', 1000)]
    return questionResults
