import csv
import random

positive_templates = [
    "The {subject} was {adj}",
    "Professor {verb} the {topic} very well",
    "The {facility} is {adj} and well maintained",
    "Loved the {aspect} of this course",
    "{adj} experience overall with the {subject}",
    "The {person} was very {adj} and helpful",
    "Great {aspect} that enhanced my learning",
    "The {topic} was explained in a {adj} way",
    "Very {adj} course structure and {aspect}",
    "Excellent {aspect} throughout the semester"
]

negative_templates = [
    "The {subject} was {adj}",
    "Professor {verb} the {topic} poorly",
    "The {facility} is {adj} and broken",
    "Hated the {aspect} of this course",
    "{adj} experience overall with the {subject}",
    "The {person} was very {adj} and unhelpful",
    "Poor {aspect} that hindered my learning",
    "The {topic} was explained in a {adj} way",
    "Very {adj} course structure and {aspect}",
    "Terrible {aspect} throughout the semester"
]

subjects = ["teaching", "course content", "lab session", "lecture", "assignment", "infrastructure"]
adjs_pos = ["excellent", "outstanding", "amazing", "great", "wonderful", "impressive", "remarkable"]
adjs_neg = ["terrible", "awful", "horrible", "bad", "poor", "disappointing", "frustrating"]
verbs = ["explained", "taught", "delivered", "presented", "covered"]
topics = ["concepts", "theory", "practicals", "basics", "advanced topics", "fundamentals"]
facilities = ["lab", "classroom", "library", "projector", "WiFi", "computer"]
aspects = ["teaching style", "pace", "difficulty", "organization", "feedback", "content"]
people = ["professor", "TA", "instructor", "faculty", "teacher"]

def generate_samples(n_per_class=200):
    samples = []
    
    # Positive
    for _ in range(n_per_class):
        t = random.choice(positive_templates)
        text = t.format(
            subject=random.choice(subjects),
            adj=random.choice(adjs_pos),
            verb=random.choice(verbs),
            topic=random.choice(topics),
            facility=random.choice(facilities),
            aspect=random.choice(aspects),
            person=random.choice(people)
        )
        samples.append((text, "positive"))
    
    # Negative
    for _ in range(n_per_class):
        t = random.choice(negative_templates)
        text = t.format(
            subject=random.choice(subjects),
            adj=random.choice(adjs_neg),
            verb=random.choice(verbs),
            topic=random.choice(topics),
            facility=random.choice(facilities),
            aspect=random.choice(aspects),
            person=random.choice(people)
        )
        samples.append((text, "negative"))
    
    # Neutral (mix with academic context)
    neutral_phrases = [
        "The course was okay", "Average difficulty level", "Standard lectures",
        "Met basic expectations", "Nothing special", "Regular college course",
        "Decent but could improve", "Standard syllabus coverage", "Normal workload",
        "Usual teaching methods", "Acceptable quality", "Fine overall"
    ]
    for _ in range(n_per_class):
        samples.append((random.choice(neutral_phrases) + " for " + random.choice(subjects), "neutral"))
    
    random.shuffle(samples)
    return samples

# Generate and save
print("Generating 450 synthetic academic feedback samples...")
with open('feedback_data.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['text', 'label'])
    for text, label in generate_samples(150):
        writer.writerow([text, label])

print("✓ Generated 450 synthetic samples in feedback_data.csv")
print("  - 150 positive samples")
print("  - 150 negative samples")
print("  - 150 neutral samples")
