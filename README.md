# Image processing with OpenCV and dlib

## Setup

With [uv](https://docs.astral.sh/uv/):

```sh
uv sync
```

Or with pip (Python 3.13+):

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Task 2 needs the dlib landmark model. Download and unpack it (run the command
again if the connection drops, the download resumes):

```sh
curl -fL -C - --create-dirs \
  -o models/shape_predictor_68_face_landmarks.dat.bz2 \
  https://dlib.net/files/shape_predictor_68_face_landmarks.dat.bz2 &&
  bunzip2 models/shape_predictor_68_face_landmarks.dat.bz2
```

## Usage

With pip, run the scripts with `python` instead of `uv run python`.

Task 1, rotation and linear contrast (`new = alpha * image + beta`):

```sh
uv run python task1.py
```

Task 2, 68 face landmarks on five photos:

```sh
uv run python task2.py
```

The results are saved to `output/task1` and `output/task2`.

## Photo credits

All photos show Keanu Reeves, come from Wikimedia Commons and are resized to
960 px in width.

- `images/red_carpet_2014.jpg`: [Keanu Reeves 2014.jpg][red-carpet]
  by anna Hanks, [CC BY 2.0][by-2]
- `images/deauville_2015.jpg`: [Keanu Reeves (crop and levels).jpg][deauville]
  by Marybel Le Pape, [CC BY-SA 4.0][by-sa-4]
- `images/comic_con_2024.jpg`: [Keanu Reeves SDCC 2024 1.jpg][comic-con]
  by Chris Roth, [CC BY-SA 2.0][by-sa-2]
- `images/sao_paulo_2019.jpg`: [Keanu Reeves-2019.jpg][sao-paulo]
  by Governo do Estado de São Paulo, [CC BY 2.0][by-2]
- `images/concert_2026.jpg`:
  [Keanu Reeves – Dogstar – Tons of Rock 2026-1.jpg][concert]
  by Birgit Fostervold, [CC BY-SA 4.0][by-sa-4]

[red-carpet]: https://commons.wikimedia.org/wiki/File:Keanu_Reeves_2014.jpg
[deauville]: https://commons.wikimedia.org/wiki/File:Keanu_Reeves_%28crop_and_levels%29.jpg
[comic-con]: https://commons.wikimedia.org/wiki/File:Keanu_Reeves_SDCC_2024_1.jpg
[sao-paulo]: https://commons.wikimedia.org/wiki/File:Keanu_Reeves-2019.jpg
[concert]: https://commons.wikimedia.org/wiki/File:Keanu_Reeves_%E2%80%93_Dogstar_%E2%80%93_Tons_of_Rock_2026-1.jpg
[by-2]: https://creativecommons.org/licenses/by/2.0/
[by-sa-2]: https://creativecommons.org/licenses/by-sa/2.0/
[by-sa-4]: https://creativecommons.org/licenses/by-sa/4.0/
