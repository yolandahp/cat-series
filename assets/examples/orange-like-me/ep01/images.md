# Image prompts

Make the sheets in `../cast.md` first. Then make these, all 9:16.

These prompts made the pictures behind `episode.mp4`, with two differences:

- **Scene 1** also had an older picture of the same office attached, so the room stayed the same.
- **Scenes 1, 4, 5 and 6** each needed one small edit afterwards. For 4, 5 and 6 the prompt now asks for the fixed version directly, and hasn't been run again. For scene 1, Gus's glasses were missing. This edit, with the picture attached, added them:

  ```
  Put eyeglasses on the grey cat in the black suit: small round glasses with a thin black metal frame, low on his nose, in front of his orange eyes, clearly visible. Everything else in the picture stays exactly the same.
  ```

## Scene 1: The promotion

Attach: `sheets/bruno.jpg`, `sheets/gus.jpg`, `sheets/peaches.jpg`
Save as: `EP01_S01.jpg`

```json
{
  "scene_id": "EP01_S01",
  "task": "Create one new vertical 9:16 picture of this scene. The attached character sheets show only how each cat looks. Don't copy their layout or background.",
  "aspect_ratio": "9:16",
  "look": "High-end 3D animated film, ultra-detailed cinematic render. Real-looking fur, big expressive eyes, very expressive faces, realistic cloth, cinematic lighting, shallow depth of field. The cats stand, walk and use their front paws like people.",
  "shot": "Medium-wide shot of all three cats, eye level",
  "characters": [
    "BRUNO: a big, round orange tabby tomcat with a white chin and green eyes",
    "GUS: a very round grey British Shorthair tomcat with thick cheeks, orange eyes and small round glasses low on his nose",
    "PEACHES: a chubby calico cat with an orange patch over her left eye and yellow eyes"
  ],
  "outfits": [
    "Bruno: an open light blue shirt over a white T-shirt and beige shorts.",
    "Gus: a sharp black suit, a white shirt and a loosened blue tie.",
    "Peaches: a white blouse with rolled-up sleeves and a dark pencil skirt."
  ],
  "first_moment": "Bruno and Peaches stand in the middle, just about to hug: Bruno on the left faces Peaches with both arms wide open and his mouth open with joy, and Peaches on the right smiles at him. Gus stands alone a few steps behind Bruno on the far left, next to a desk, calm, one front paw in his pocket, and looks past Bruno at Peaches. Nobody touches Gus.",
  "place": "A modern company office with grey cubicles, desks, computer monitors and ceiling lights.",
  "lighting": "Cool office light with clear shadows.",
  "avoid": "extra cats, people, text, logos, watermark"
}
```

## Scene 2: Night shift

Attach: `EP01_S01.jpg`, `sheets/bruno.jpg`
Save as: `EP01_S02.jpg`

```json
{
  "scene_id": "EP01_S02",
  "task": "Create one new vertical 9:16 picture of this scene. The attached character sheets show only how each cat looks. Don't copy their layout or background.",
  "room": "The first attached picture is scene 1. Use the same room: same furniture, walls and windows. Don't copy its cats or their poses.",
  "aspect_ratio": "9:16",
  "look": "High-end 3D animated film, ultra-detailed cinematic render. Real-looking fur, big expressive eyes, very expressive faces, realistic cloth, cinematic lighting, shallow depth of field. The cats stand, walk and use their front paws like people.",
  "shot": "Medium shot from the front, across the desk, eye level",
  "characters": [
    "BRUNO: a big, round orange tabby tomcat with a white chin and green eyes"
  ],
  "outfits": [
    "Bruno: an open light blue shirt over a white T-shirt and beige shorts."
  ],
  "first_moment": "Bruno sits alone at one desk between two tall piles of blank white papers. His right front paw holds one phone to his ear. His left front paw holds one wooden stamp over a paper. Tired eyes, ears a little low.",
  "place": "A modern company office with grey cubicles, desks, computer monitors and ceiling lights.",
  "lighting": "Dark office at night. One desk lamp lights Bruno, blue moonlight behind him.",
  "avoid": "extra cats, people, text, logos, watermark"
}
```

## Scene 3: So lonely

Attach: `sheets/peaches.jpg`, `sheets/gus.jpg`
Save as: `EP01_S03.jpg`

```json
{
  "scene_id": "EP01_S03",
  "task": "Create one new vertical 9:16 picture of this scene. The attached character sheets show only how each cat looks. Don't copy their layout or background.",
  "aspect_ratio": "9:16",
  "look": "High-end 3D animated film, ultra-detailed cinematic render. Real-looking fur, big expressive eyes, very expressive faces, realistic cloth, cinematic lighting, shallow depth of field. The cats stand, walk and use their front paws like people.",
  "shot": "Wide shot of the living room, eye level",
  "characters": [
    "PEACHES: a chubby calico cat with an orange patch over her left eye and yellow eyes",
    "GUS: a very round grey British Shorthair tomcat with thick cheeks, orange eyes and small round glasses low on his nose"
  ],
  "outfits": [
    "Peaches: a white blouse with rolled-up sleeves and a dark pencil skirt.",
    "Gus: a sharp black suit, a white shirt and a loosened blue tie."
  ],
  "first_moment": "Peaches and Gus stand in the middle of the room in a dance pose, seen from the side. Peaches holds one phone to her ear with her right front paw. Her left front paw is in Gus's paw. Gus has one red rose between his teeth and one front paw on her back. Both look very pleased.",
  "place": "The living room of a cozy beach house: one white couch, a wooden floor, one front door on the left, and big windows with the ocean behind them and thin white curtains.",
  "lighting": "Night. Warm lamp light inside, dark blue ocean and moon outside the windows.",
  "avoid": "extra cats, people, text, logos, watermark"
}
```

## Scene 4: The orange crib

Attach: `EP01_S03.jpg`, `sheets/bruno.jpg`, `sheets/peaches.jpg`
Save as: `EP01_S04.jpg`

```json
{
  "scene_id": "EP01_S04",
  "task": "Create one new vertical 9:16 picture of this scene. The attached character sheets show only how each cat looks. Don't copy their layout or background.",
  "room": "The first attached picture is scene 3. Use the same room: same furniture, walls and windows. Don't copy its cats or their poses.",
  "aspect_ratio": "9:16",
  "look": "High-end 3D animated film, ultra-detailed cinematic render. Real-looking fur, big expressive eyes, very expressive faces, realistic cloth, cinematic lighting, shallow depth of field. The cats stand, walk and use their front paws like people.",
  "shot": "Medium-wide shot of both cats, eye level",
  "characters": [
    "BRUNO: a big, round orange tabby tomcat with a white chin and green eyes",
    "PEACHES: a chubby calico cat with an orange patch over her left eye and yellow eyes"
  ],
  "outfits": [
    "Bruno: an open light blue shirt over a white T-shirt and beige shorts.",
    "Peaches: a white blouse with rolled-up sleeves and a dark pencil skirt, with a big, round pregnant belly under the blouse."
  ],
  "first_moment": "Bruno kneels on the left next to one wooden baby crib that is half painted bright orange. His right front paw holds one paintbrush, and he has one dab of orange paint on his nose. He looks up at Peaches, beaming. Peaches stands on the right, turned a little to the side, nine months pregnant: her belly is as round as a ball and pushes her blouse far out. Both front paws hold it, and she smiles.",
  "place": "The living room of a cozy beach house: one white couch, a wooden floor, one front door on the left, and big windows with the ocean behind them and thin white curtains.",
  "lighting": "Bright morning sunlight through the windows.",
  "avoid": "extra cats, people, text, logos, watermark"
}
```

## Scene 5: Oh

Attach: `sheets/peaches.jpg`, `sheets/mochi.jpg`, `sheets/kitten.jpg`
Save as: `EP01_S05.jpg`

```json
{
  "scene_id": "EP01_S05",
  "task": "Create one new vertical 9:16 picture of this scene. The attached character sheets show only how each cat looks. Don't copy their layout or background.",
  "aspect_ratio": "9:16",
  "look": "High-end 3D animated film, ultra-detailed cinematic render. Real-looking fur, big expressive eyes, very expressive faces, realistic cloth, cinematic lighting, shallow depth of field. The cats stand, walk and use their front paws like people.",
  "shot": "Wide shot of the hospital room",
  "characters": [
    "PEACHES: a chubby calico cat with an orange patch over her left eye and yellow eyes",
    "MOCHI: a big, fluffy cream Persian cat with a flat face and copper eyes",
    "KITTEN: a tiny newborn grey British Shorthair kitten with thick round cheeks and orange eyes"
  ],
  "outfits": [
    "Peaches: a pale blue hospital gown.",
    "Mochi: a white nurse uniform.",
    "Kitten: wrapped in one white blanket, face and ears showing."
  ],
  "first_moment": "Peaches lies in the hospital bed on the right, tired and relieved, head on the pillow. Mochi stands on the left with her back half turned to us, holding one small bundle in a white blanket in both front paws. At the edge of the blanket we see only a bit of the baby's grey fur, not its face. One open, plain orange snack bag of cheese puffs without any text stands on the small table next to the bed.",
  "place": "A clean hospital room: one hospital bed, one clear baby crib next to it, one window, pale walls.",
  "lighting": "Clean, bright hospital light.",
  "avoid": "extra cats, people, text, logos, watermark"
}
```

## Scene 6: Cheese

Attach: `EP01_S05.jpg`, `sheets/peaches.jpg`, `sheets/mochi.jpg`, `sheets/kitten.jpg`
Save as: `EP01_S06.jpg`

```json
{
  "scene_id": "EP01_S06",
  "task": "Create one new vertical 9:16 picture of this scene. The attached character sheets show only how each cat looks. Don't copy their layout or background.",
  "room": "The first attached picture is scene 5. Use the same room: same furniture, walls and windows. Don't copy its cats or their poses.",
  "aspect_ratio": "9:16",
  "look": "High-end 3D animated film, ultra-detailed cinematic render. Real-looking fur, big expressive eyes, very expressive faces, realistic cloth, cinematic lighting, shallow depth of field. The cats stand, walk and use their front paws like people.",
  "shot": "Medium shot of the crib and both cats, eye level",
  "characters": [
    "PEACHES: a chubby calico cat with an orange patch over her left eye and yellow eyes",
    "MOCHI: a big, fluffy cream Persian cat with a flat face and copper eyes",
    "KITTEN: a tiny newborn grey British Shorthair kitten with thick round cheeks and orange eyes"
  ],
  "outfits": [
    "Peaches: a pale blue hospital gown.",
    "Mochi: a white nurse uniform.",
    "Kitten: wrapped in one white blanket, face and ears showing."
  ],
  "first_moment": "The grey kitten lies completely inside the one clear crib in the middle, on its back, face up. Nothing of it touches the bed. Peaches leans over it from the right. Her left front paw holds one open, plain orange snack bag of cheese puffs without any text, and her right front paw is raised, covered in bright orange cheese powder. Her face is very serious. Mochi stands on the left, both front paws on her own cheeks, shocked.",
  "place": "A clean hospital room: one hospital bed, one clear baby crib next to it, one window, pale walls.",
  "lighting": "Clean, bright hospital light.",
  "avoid": "extra cats, people, text, logos, watermark"
}
```

## Scene 7: Perfect

Attach: `EP01_S05.jpg`, `sheets/bruno.jpg`, `sheets/peaches.jpg`, `sheets/kitten-orange.jpg`
Save as: `EP01_S07.jpg`

```json
{
  "scene_id": "EP01_S07",
  "task": "Create one new vertical 9:16 picture of this scene. The attached character sheets show only how each cat looks. Don't copy their layout or background.",
  "room": "The first attached picture is scene 5. Use the same room: same furniture, walls and windows. Don't copy its cats or their poses.",
  "aspect_ratio": "9:16",
  "look": "High-end 3D animated film, ultra-detailed cinematic render. Real-looking fur, big expressive eyes, very expressive faces, realistic cloth, cinematic lighting, shallow depth of field. The cats stand, walk and use their front paws like people.",
  "shot": "Medium-wide shot of the bed and the space next to it, eye level",
  "characters": [
    "BRUNO: a big, round orange tabby tomcat with a white chin and green eyes",
    "PEACHES: a chubby calico cat with an orange patch over her left eye and yellow eyes",
    "KITTEN: a tiny newborn grey British Shorthair kitten with thick round cheeks and orange eyes"
  ],
  "outfits": [
    "Bruno: an open light blue shirt over a white T-shirt and beige shorts.",
    "Peaches: a pale blue hospital gown.",
    "Kitten: wrapped in one white blanket, its grey fur hidden under bright orange cheese powder, so its whole face and both ears look orange."
  ],
  "first_moment": "Bruno has just run in and stands on the left next to the bed. He holds the orange-powdered baby in its white blanket in both front paws at chest height and looks down at it, eyes huge with joy. Peaches sits up in the bed on the right, front paws in her lap, with a stiff, nervous smile.",
  "place": "A clean hospital room: one hospital bed, one clear baby crib next to it, one window, pale walls.",
  "lighting": "Clean, bright hospital light with a warm glow.",
  "avoid": "extra cats, people, text, logos, watermark"
}
```

## Scene 8: Meet my son

Attach: `EP01_S04.jpg`, `sheets/bruno.jpg`, `sheets/gus.jpg`, `sheets/kitten-orange.jpg`
Save as: `EP01_S08.jpg`

```json
{
  "scene_id": "EP01_S08",
  "task": "Create one new vertical 9:16 picture of this scene. The attached character sheets show only how each cat looks. Don't copy their layout or background.",
  "room": "The first attached picture is scene 4. Use the same room: same furniture, walls and windows. Don't copy its cats or their poses.",
  "aspect_ratio": "9:16",
  "look": "High-end 3D animated film, ultra-detailed cinematic render. Real-looking fur, big expressive eyes, very expressive faces, realistic cloth, cinematic lighting, shallow depth of field. The cats stand, walk and use their front paws like people.",
  "shot": "Medium shot of both cats, eye level",
  "characters": [
    "BRUNO: a big, round orange tabby tomcat with a white chin and green eyes",
    "GUS: a very round grey British Shorthair tomcat with thick cheeks, orange eyes and small round glasses low on his nose",
    "KITTEN: a tiny newborn grey British Shorthair kitten with thick round cheeks and orange eyes"
  ],
  "outfits": [
    "Bruno: an open light blue shirt over a white T-shirt and beige shorts.",
    "Gus: a sharp black suit, a white shirt and a loosened blue tie.",
    "Kitten: wrapped in one white blanket, its grey fur hidden under bright orange cheese powder, so its whole face and both ears look orange."
  ],
  "first_moment": "A welcome home party: white and blue balloons float behind the couch, and the one crib, now fully painted orange, stands on the left. The floor is clean: no paint can, no brush and no cloth. Bruno stands on the left, chest out, and holds the orange-powdered baby in its white blanket in both front paws at chest height. Gus stands on the right with his front paws at his sides and looks at the baby politely.",
  "place": "The living room of a cozy beach house: one white couch, a wooden floor, one front door on the left, and big windows with the ocean behind them and thin white curtains.",
  "lighting": "Warm afternoon light through the windows.",
  "avoid": "extra cats, people, text, logos, watermark"
}
```

## Scene 9: Achoo

Attach: `EP01_S08.jpg`, `sheets/bruno.jpg`, `sheets/gus.jpg`, `sheets/kitten-orange.jpg`
Save as: `EP01_S09.jpg`

```json
{
  "scene_id": "EP01_S09",
  "task": "Create one new vertical 9:16 picture of this scene. The attached character sheets show only how each cat looks. Don't copy their layout or background.",
  "room": "The first attached picture is scene 8. Use the same room: same furniture, walls and windows. Don't copy its cats or their poses.",
  "aspect_ratio": "9:16",
  "look": "High-end 3D animated film, ultra-detailed cinematic render. Real-looking fur, big expressive eyes, very expressive faces, realistic cloth, cinematic lighting, shallow depth of field. The cats stand, walk and use their front paws like people.",
  "shot": "Medium close-up of the baby between both cats, eye level",
  "characters": [
    "BRUNO: a big, round orange tabby tomcat with a white chin and green eyes",
    "GUS: a very round grey British Shorthair tomcat with thick cheeks, orange eyes and small round glasses low on his nose",
    "KITTEN: a tiny newborn grey British Shorthair kitten with thick round cheeks and orange eyes"
  ],
  "outfits": [
    "Bruno: an open light blue shirt over a white T-shirt and beige shorts.",
    "Gus: a sharp black suit, a white shirt and a loosened blue tie.",
    "Kitten: wrapped in one white blanket, its grey fur hidden under bright orange cheese powder, so its whole face and both ears look orange."
  ],
  "first_moment": "The same party with white and blue balloons. The orange-powdered baby in its white blanket is in the middle of the picture, held up by Bruno in both front paws. Its nose is wrinkled and its eyes are squeezed half shut, just before a sneeze. Bruno on the left and Gus on the right lean in close and look at it.",
  "place": "The living room of a cozy beach house: one white couch, a wooden floor, one front door on the left, and big windows with the ocean behind them and thin white curtains.",
  "lighting": "Warm afternoon light through the windows.",
  "avoid": "extra cats, people, text, logos, watermark"
}
```

## Scene 10: Your face

Attach: `EP01_S08.jpg`, `sheets/bruno.jpg`, `sheets/gus.jpg`, `sheets/kitten.jpg`
Save as: `EP01_S10.jpg`

```json
{
  "scene_id": "EP01_S10",
  "task": "Create one new vertical 9:16 picture of this scene. The attached character sheets show only how each cat looks. Don't copy their layout or background.",
  "room": "The first attached picture is scene 8. Use the same room: same furniture, walls and windows. Don't copy its cats or their poses.",
  "aspect_ratio": "9:16",
  "look": "High-end 3D animated film, ultra-detailed cinematic render. Real-looking fur, big expressive eyes, very expressive faces, realistic cloth, cinematic lighting, shallow depth of field. The cats stand, walk and use their front paws like people.",
  "shot": "Medium shot of both cats and the baby, eye level",
  "characters": [
    "BRUNO: a big, round orange tabby tomcat with a white chin and green eyes",
    "GUS: a very round grey British Shorthair tomcat with thick cheeks, orange eyes and small round glasses low on his nose",
    "KITTEN: a tiny newborn grey British Shorthair kitten with thick round cheeks and orange eyes"
  ],
  "outfits": [
    "Bruno: an open light blue shirt over a white T-shirt and beige shorts, with orange powder on his white chin and all over his T-shirt.",
    "Gus: a sharp black suit, a white shirt and a loosened blue tie, with a little orange powder on the shoulders, face clean.",
    "Kitten: wrapped in one white blanket, face and ears showing."
  ],
  "first_moment": "The same party with white and blue balloons, and a little orange dust in the air. Bruno on the left holds the baby in its white blanket in both front paws. The baby is clean and grey now, and its face is turned to us. Bruno stares down at it, mouth a little open, no smile. Gus stands on the right, stiff, and looks at the baby too.",
  "place": "The living room of a cozy beach house: one white couch, a wooden floor, one front door on the left, and big windows with the ocean behind them and thin white curtains.",
  "lighting": "Warm late light with long, dramatic shadows.",
  "avoid": "extra cats, people, text, logos, watermark"
}
```
