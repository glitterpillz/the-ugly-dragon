def pause():
    input("\n[Press Enter to continue...]")

def show_paragraph(text):
    print(text)
    pause()
    
def get_choice(prompt, options):
    '''
    prompt: string shown before input
    options: dict like {"1": "left_path", "2": "right_path"}
    returns the value (e.g. "left_path") for a valid key
    '''
    while True:
        print()
        print(prompt)
        for key, description in options.items():
            # description here is just label text, not branch name
            print(f"{key}) {description['label']}")
        choice = input("> ").strip()
        if choice in options:
            return options[choice]["value"]
        print("Please choose a valid option.\n")
        
        
#?################ STORY SECTIONS #################


def intro():
    show_paragraph(
        "In a quiet valley tucked between sharp, blue-gray mountains, "
        "there lived a family of dragons. Their scales gleamed like polished "
        "jewels, and their wings cast long shadows over the treetops as they "
        "practiced flying in the pale morning light. One spring, the mother "
        "dragon hatched a nest of eggs—each one cracking open to reveal a "
        "perfect, shining baby dragon… except for one."
    )

    show_paragraph(
        "The last egg split with a tired little pop, and out tumbled a creature "
        "with too-small wings, stubby horns, and teeth that went in several "
        "different directions at once. His scales weren't gleaming or elegant; "
        "they were lumpy and dull, like someone had tried to paint him in the dark. "
        "The mother dragon blinked, tilted her head, and said nothing. "
        "She named him Wilbraham anyway."
    )

    show_paragraph(
        "As the weeks passed, the other dragon children learned to glide from "
        "boulder to boulder, then leap into the air and ride the wind. Wilbraham "
        "flapped and flailed, but mostly just bonked into rocks and bushes. When "
        "the others practiced breathing fire, they produced bright, clean streams "
        "of flame. Wilbraham coughed, wheezed, and managed a single, confused puff "
        "of smoke that smelled like burnt toast."
    )

    show_paragraph(
        "At first, the other dragons only snickered. Then the snickers turned into "
        "jokes, and the jokes turned into open laughter. They called him 'Crooked "
        "Teeth' and 'Wilbraham the Wingless' and 'That One.' Even when he tried to "
        "laugh along, his chest felt heavy, like a stone he couldn't put down."
    )

    show_paragraph(
        "One chilly morning, after Wilbraham tripped over his own tail and knocked "
        "over a row of carefully stacked treasure, the grown dragons had a long, "
        "quiet conversation. They avoided his eyes. When they were done, they told "
        "him he didn't quite 'fit the village's needs.' The words were polite, but "
        "the meaning was not. By sunset, Wilbraham was standing at the edge of the "
        "valley with a small bundle of things and no place to belong."
    )

    show_paragraph(
        "He walked until the dragon village was just a memory behind him, the "
        "mountains shrinking into a jagged line against the sky. The forest ahead "
        "was thick and green, its paths half-hidden beneath roots and fallen leaves. "
        "Wilbraham's stubby wings drooped. His tail dragged. Every step was a little "
        "heavier than the last."
    )

    show_paragraph(
        "After a long while, the path split into two. To the left, the trail dipped "
        "into a cool, shaded stretch of woods where the air smelled like damp earth "
        "and distant water. To the right, the path climbed toward bright treetops, "
        "full of birdsong and rustling leaves. Wilbraham stared at both paths. "
        "Neither one promised anything. Neither one promised him a place."
    )
    

def left_path_with_joseph():
    show_paragraph(
        "Wilbraham steps onto the shaded path. The air grows cooler, and the soft "
        "sound of water trickling over stones follows him as he walks. The ground "
        "turns spongy with moss. Fireflies wink between the reeds, even though it "
        "isn't quite dark yet."
    )

    show_paragraph(
        "Near a shallow pool, a small frog in an immaculate little vest stands on a "
        "rock, clearing his throat as if about to address an invisible audience. "
        "He spots Wilbraham, straightens proudly, and gives a prim little bow."
    )

    show_paragraph(
        "'Ah,' the frog says, in a very proper voice, 'Right on time. I am Joseph "
        "Wembley. I have been expecting someone unusual.' He studies Wilbraham from "
        "ears to tail, nodding thoughtfully, as if checking off items on a list."
    )

    show_paragraph(
        "'You are clearly meant for great things,' Joseph continues. 'You may not "
        "know exactly what you are yet, but that is what stories are for. Come along. "
        "We will sort it out together.'"
    )
    
    choice = get_choice(
        "What does Wilbraham do next?",
        {
            "1": {
                "label": "Let Joseph lead him deeper into the marsh.",
                "value": "frog_community"
            },
            "2": {
                "label": "Ask Joseph to share their adventures with others.",
                "value": "book_series"
            }
        }
    )
    
    if choice == "frog_community":
        ending_frog_community()
    else:
        ending_book_series()
        

def ending_frog_community():
    show_paragraph(
        "Joseph guides Wilbraham through the cattails and over slick stones until "
        "they reach a wide, bustling swamp. Frogs of every shade and size turn to "
        "stare at the newcomer. Joseph hops up on a log and announces, with great "
        "formality, that he has discovered a 'remarkable giant friend.'"
    )

    show_paragraph(
        "The frogs are cautious at first, but they soon realize Wilbraham is gentle "
        "and terribly clumsy in a way that is, somehow, comforting. They show him "
        "how to help gather food, how to lift things they cannot, and how to make "
        "space for himself without shrinking. They never ask him to be smaller or "
        "smoother or shinier."
    )

    show_paragraph(
        "The swamp becomes noisy and warm with shared meals, odd little songs, and "
        "the steady rhythm of a place that has room for him. Wilbraham still doesn't "
        "know exactly what he is—but for the first time, he knows he belongs.\n\n"
        "THE END."
    )
    
    
def ending_book_series():
    show_paragraph(
        "Joseph taps his chin with one careful finger. 'Yes,' he says. 'You are "
        "right. Some stories are not meant to be hidden. We will make sure the "
        "world hears about you.'"
    )

    show_paragraph(
        "He begins carrying a tiny notebook wherever they go, scribbling down "
        "details as Wilbraham splashes through ponds, rescues stuck turtles, and "
        "tries (and fails) to leap like a frog. Whenever Wilbraham worries he is "
        "too strange, Joseph calmly replies, 'That is precisely the point.'"
    )

    show_paragraph(
        "Years later, shelves all over the land are filled with little books about "
        "a curious, mixed-up creature named Wilbraham and the steadfast frog who "
        "refused to give up on him. Children fall asleep clutching those stories, "
        "dreaming of places where they, too, are allowed to be odd and important.\n\n"
        "THE END."
    )
    
    
    
def right_path_with_york():
    show_paragraph(
        "Wilbraham chooses the bright trail. The trees thin out just enough for "
        "sunlight to spill across the path in warm, shifting patches. Birds chatter "
        "overhead, hopping from branch to branch like they're trading secrets."
    )

    show_paragraph(
        "A blur of feathers swoops down and nearly collides with his nose. The bird "
        "flutters back, eyes wide and delighted. 'Whoa!' he exclaims. 'You're… big. "
        "And… something. I'm York!'"
    )

    show_paragraph(
        "York circles him a few times, squinting like he's trying to solve a very "
        "difficult riddle. 'You look like you'd be good at, um… numbers. Or poetry. "
        "Or something heroic. Anyway, I think we're supposed to team up. Stories "
        "like this usually have teams.'"
    )

    show_paragraph(
        "Wilbraham isn't sure what that means, but York's enthusiasm is warm and "
        "loud and somehow comforting. For the first time since leaving the valley, "
        "someone seems excited that he exists."
    )
    
    choice = get_choice(
        "Where should they go first?",
        {
            "1": {
                "label": "Let York guide him to a place York considers important.",
                "value": "hippo_family"
            },
            "2": {
                "label": "Visit York's own home and meet whoever lives there.",
                "value": "york_family"
            }
        }
    )
    
    if choice == "hippo_family":
        hippo_branch()
    else:
        ending_york_family()
        
    
def hippo_branch():
    show_paragraph(
        "York flies ahead, occasionally doubling back to make sure Wilbraham is "
        "still following. They leave the forest for a wide, river-fed plain where "
        "the earth is soft and the air hums with insects. The river glitters as it "
        "winds through the land like a silver ribbon."
    )

    show_paragraph(
        "Near the water's edge, Wilbraham sees large, round shapes basking in the "
        "mud. They look up as he approaches—broad faces, wide mouths, small ears "
        "twitching in surprise. Something in Wilbraham's chest lurches, like a "
        "puzzle piece finally sliding into place."
    )

    show_paragraph(
        "The creatures wade closer, eyes shining. One of them studies him carefully "
        "and says, 'We've been missing someone who looks just like you.' York lands "
        "on Wilbraham's shoulder, nodding enthusiastically, as though everything is "
        "finally coming together."
    )
    
    show_paragraph(
        "Wilbraham blinks, confused. He looks down at his wide feet, his thick legs, "
        "his barrel-shaped body. He opens his mouth and notices, for the first time, "
        "that his teeth are not jagged dragon fangs at all, but strong, flat teeth "
        "perfect for chewing river plants. A strange, quiet certainty settles over "
        "him. He was never a dragon with problems. He was a hippo with misplaced "
        "expectations."
    )
    
    show_paragraph(
        "He tries to flap his wings out of habit, only to realize he doesn't have "
        "any. He has never had any. He has shoulders specifically designed for "
        "mud-related lounging. 'This explains... so much,' he mutters."
    )


    
    choice = get_choice(
        "What happens as time passes in this new place?",
        {
            "1": {
                "label": "Tensions grow between different groups who share the land.",
                "value": "dragon_reunion"
            },
            "2": {
                "label": "Trouble arrives from far away, testing old connections.",
                "value": "hippos_save_dragons"
            }
        }
    )
    
    if choice == "dragon_reunion":
        ending_dragon_reunion()
    else:
        ending_hippos_save_dragons()
        
    

def ending_york_family():    
    show_paragraph(
        "York leads Wilbraham to a tall, creaking tree crowded with nests. Birds "
        "of all sizes and colors peek out from the branches, whispering and "
        "gasping at the sight of him. One bird, with particularly shiny feathers, "
        "drops down and bumps York with her shoulder."
    )

    show_paragraph(
        "'This is my sister, Splenda,' York announces proudly. Splenda tilts her "
        "head, considering Wilbraham with a thoughtful smile that makes his tail "
        "curl with nervousness."
    )

    show_paragraph(
        "Over time, the three of them build something entirely new at the edge of "
        "the forest: a cozy, colorful place where creatures of all kinds come to "
        "talk, rest, and have their claws, scales, or feathers carefully decorated. "
        "Wilbraham discovers he has a talent for careful, patient work, turning "
        "scratched claws into tiny works of art.\n\n"
        "He never becomes the dragon his village wanted—but he becomes something "
        "brighter, stranger, and entirely his own.\n\n"
        "THE END."
    )
    
    
def ending_dragon_reunion():
    show_paragraph(
        "Word spreads that the wide, gentle land of the river is rich and peaceful. "
        "One day, shadows fall over the water as dragons descend, their wings "
        "stirring the air. They want space, and treasure, and control."
    )

    show_paragraph(
        "Wilbraham steps between the dragons and the hippos, heart pounding. The "
        "dragons stare at him, startled. For a long moment, no one speaks. Then one "
        "of them whispers his name, as if afraid he might vanish if they say it too "
        "loudly."
    )

    show_paragraph(
        "Memories rush back—teasing, shame, and the long walk away from home—but "
        "so does something new. The dragons' eyes are wet. Their faces are softer. "
        "They did not expect to see him again. They did not expect him to have a "
        "place that fits."
    )

    show_paragraph(
        "Wilbraham tells them he belongs here now, but he will visit when the sky "
        "is clear and the wind is kind. The dragons pull back, leaving the land in "
        "peace. The river valley stays whole, and so does he.\n\n"
        "THE END."
    )

    
    
def ending_hippos_save_dragons():
    show_paragraph(
        "Storms and stories travel far. One day, news reaches the river that a camp "
        "of dragons is under attack by humans who do not understand them and do not "
        "care to try. Wilbraham feels something twist inside him, a tug he cannot "
        "ignore."
    )

    show_paragraph(
        "He asks his new family for help. The hippos exchange a single look, then "
        "nod. They move as one—silent, powerful shadows across the water and land. "
        "Humans who thought themselves fearless learn very quickly that they are "
        "not."
    )

    show_paragraph(
        "The hippos scatter the attackers, smashing their machines and sending them "
        "fleeing. The dragons are left blinking in stunned silence as Wilbraham "
        "steps forward. He is not the clumsy, lonely creature who left the valley. "
        "He is something larger, steadier, and surrounded by people who chose him."
    )

    show_paragraph(
        "He does not stay in the camp, but he does not vanish from their lives, "
        "either. Sometimes, dragons and hippos share the same riverbank, trading "
        "stories beneath the same stars.\n\n"
        "THE END."
    )
    


#?################ PLAY STORY FUNCTION #################

def play_story():
    intro()
    
    first_choice = get_choice(
        "Which path does Wilbraham choose?",
        {
            "1": {
                "label": "The cool, shaded trail leading toward distant water.",
                "value": "left"
            },
            "2": {
                "label": "The bright, lively trail that climbs toward the treetops.",
                "value": "right"
            }
        }
    )
    
    if first_choice == "left":
        left_path_with_joseph()
    else:
        right_path_with_york()
    
    print("\nThank you for reading Wilbraham's story this time!")


#?################ MAIN #################

def main():
    print("WELCOME TO: THE UGLY DRAGON (An Interactive Story)\n")
    pause()

    while True:
        play_story()

        # Ask if the player wants to replay with different choices
        again = input("\nWould you like to try a different path? (y/n): ").strip().lower()
        while again not in ("y", "n"):
            again = input("Please enter 'y' or 'n': ").strip().lower()

        if again == "n":
            print("\nGoodbye! Thanks for spending time with Wilbraham.")
            break
        else:
            print("\nRestarting the story...\n")
            pause()
    
    
if __name__ == "__main__":
    main()