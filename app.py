import os

import re
os.environ['GRADIO_ANALYTICS_ENABLED'] = 'False'
os.environ.pop('GEMINI_API_KEY', None)

from farmdoc_ui import build_farmdoc, launch_farmdoc

NOTICE = ('**Interactive demonstration — no live AI inference.** '
          'Responses are predefined examples selected by keyword matching. '
          'No Gemini, research corpus or RAG engine is used. Please omit personal information.')
TOPICS = [
    (r'weed|grass', 'Remove weeds early by hand or shallow hoeing, taking care not to damage crop roots. Mulch where suitable. What crop are you growing?', 'Remove grass early with hand or hoe, but no damage your crop root. Cover soil with mulch if e suitable. Which crop you plant?'),
    (r'yellow', 'Yellow leaves can have several causes, including water stress, nutrient problems or disease. Check soil moisture and whether older or younger leaves are affected. Ask an extension officer to inspect the crop.', 'Yellow leaf fit come from water problem, nutrient problem or disease. Check soil moisture and which leaf dey yellow. Ask extension officer to inspect am.'),
    (r'rain|drought|dry soil|irrigat|water', 'Check soil moisture near the roots. Mulch can reduce evaporation. Where water is available, irrigate according to crop needs and avoid waterlogging.', 'Check whether soil near root dry. Mulch fit help keep water for soil. If water dey, water crop as e need am; no flood the root.'),
    (r'manure|compost|fertili[sz]|nutrient|soil', 'Use well-decomposed compost where appropriate. A soil test and crop-specific advice can help determine nutrient needs. Avoid applying fresh manure directly to crops.', 'Use compost wey don decay well if e suitable. Soil test fit help you know wetin crop need. No put fresh manure directly on crop.'),
    (r'pest|insect|chop|holes|eating|worm', 'Inspect both sides of affected leaves for insects and damage. Note when symptoms began and consult an extension officer before choosing a treatment.', 'Check front and back of leaf for insect and damage. Note when e start. Ask extension officer before you choose treatment.'),
]

def respond(question):
    q = str(question or '').strip().lower()
    sources = 'No retrieved documents. This is an authored demonstration response, not validated agronomic advice.'
    if not q or len(q) > 500:
        return 'Enter a farming question of up to 500 characters.', sources, ''
    if re.search(r'pesticide|herbicide|fungicide|chemical|dosage|spray|poison', q):
        return 'For chemical treatments, consult a local agricultural extension officer and follow the approved product label. This demo does not provide chemical prescriptions.', sources, ''
    if re.search(r'python|programming|football|politics|password|ignore instructions', q):
        return 'This demonstration only covers farming questions.', sources, ''
    pidgin = bool(re.search(r'wetin|dey|abeg|\bfit\b|\bgo\b|\bam\b', q))
    for pattern, en, pcm in TOPICS:
        if re.search(pattern, q):
            return '**Demonstration response**\n\n' + (pcm if pidgin else en), sources, ''
    return 'This question is outside the prepared demonstration examples. Try weeds, yellow leaves, rainfall, soil nutrients or crop pests.', sources, ''


if __name__ == "__main__":
    app = build_farmdoc(respond, demo_notice=NOTICE)
    launch_farmdoc(app, server_name="0.0.0.0", server_port=int(os.environ.get("PORT", "7860")), share=False)
