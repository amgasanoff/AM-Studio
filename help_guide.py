from PyQt6 import QtWidgets
from i18n import get_lang


def build_help_tab(app_version: str, outputs_dir: str) -> QtWidgets.QWidget:
    is_ru = get_lang() == "ru"
    tab_help = QtWidgets.QWidget()
    h_lay = QtWidgets.QVBoxLayout(tab_help)
    guide = (
        f"""AM-Studio {app_version} — Руководство пользователя

Локальная студия генерации, реставрации и увеличения фото поверх stable-diffusion.cpp (Vulkan / Metal / CPU) без Python и PyTorch.

1. БЫСТРЫЙ СТАРТ ЗА 3 ШАГА (ДЛЯ НОВИЧКОВ)
• Шаг 1 — Скачайте модель: нажмите красную кнопку «Скачать модели…» слева вверху. Для создания картинок по тексту подойдёт FLUX.2 Klein 4B или Z-Image-Turbo 6B; для реставрации и правки фото — Fibo 2.0 Edit Turbo (все нужные компоненты скачаются и подключатся автоматически).
• Шаг 2 — Выберите режим: в блоке «РЕЖИМ» выберите «Создать» (генерация с нуля), «Редактировать» (правка или реставрация фото) или «Увеличить» (нейросетевой апскейл без перерисовки).
• Шаг 3 — Запустите: в режиме «Создать» напишите промпт (или выберите сохранённый ассет); в режиме «Редактировать» перетащите фото в окно, выберите сценарий в списке «Пресеты» (например, реставрация старого фото) и нажмите «Сгенерировать» (Ctrl+Enter).
• Где лежат результаты: все готовые кадры сразу появляются в правой ленте «РЕЗУЛЬТАТЫ» и сохраняются в {outputs_dir} (можно задать свой префикс имени файла и галочку «В папку» над кнопкой «Сгенерировать»).

2. УВЕЛИЧЕНИЕ ФОТО (РЕЖИМ «УВЕЛИЧИТЬ») И КАЛЬКУЛЯТОР МАСШТАБА (✎)
• Простое увеличение 2x / 4x: переключите режим на «Увеличить», выберите фото и нажмите «Увеличить 2x» или «Увеличить 4x» (модель ESRGAN скачивается во вкладке «⬇ Модели», промпт не нужен).
• Точный масштаб (✎ 1.3x / %): нажмите кнопку «✎» рядом с выбором разрешения (или «✎ 1.3x / %» в режиме «Увеличить»), чтобы задать произвольный множитель (0.25x–4.00x / 25%–400%) или длинную сторону в пикселях с расчётом мегапикселей и печатного формата при 300 PPI.

3. РЕСТАВРАЦИЯ, МАСКА И ПАКЕТНАЯ ОБРАБОТКА
• Готовые пресеты: выберите сценарий из списка «Пресеты» (реставрация с сохранением лиц, раскрашивание ч/б снимков, удаление лишних объектов, расширение краёв кадра Uncrop). Вы также можете сохранять свои пресеты вместе с подключёнными LoRA и их весами («+ Сохранить»).
• Несколько референс-фото: после выбора основного снимка можно добавить «+ Фото 2» и «+ Фото 3» для переноса объекта на новый фон или объединения кадров.
• Крупные сканы (> 1600 px): отметьте «🧩 HD по фрагментам», чтобы отреставрировать снимок в полном разрешении по частям с передачей общего кадра для защиты от лишних деталей на фоне.
• Пакетная обработка папки: нажмите «📂 Папка…», укажите каталог с фотографиями и нажмите «Сгенерировать» (или «Увеличить» в режиме апскейла), чтобы обработать всю серию подряд.
• Сравнение и ручная правка: используйте «◫ До / После» (шторка сравнения), «◈ Изменения» (подсветка правок), «🎯 Маска» (закрасьте область на исходном фото для точечной перерисовки) и «🖌 Кисть» (мягкий возврат деталей оригинала поверх результата).

4. АНАЛИЗАТОР КАРТИНОК (👁) И ПАРАМЕТРЫ
• Описание фото в промпт (👁): нажмите «👁» над полем промпта, чтобы нейросеть Qwen3-VL сама составила описание изображения (поддерживаются PNG, JPEG, WebP). Если перед нажатием вписать короткую подсказку (например, «только одежда» или «поза и камера»), модель опишет только этот аспект.
• Steps и CFG: для современных Turbo-моделей (Fibo 2.0, FLUX.2 Klein, Krea 2) держите Steps = 4–6 и CFG = 1.0 (автоподбор выставляет их сам). Для Qwen-Image 2.1 — Steps = 20, CFG = 4.0.
• Seed и 📌: нажмите «📌» рядом с полем Seed, чтобы закрепить удачную композицию и доработать промпт без смены ракурса.
• Общая папка ComfyUI: в настройках («⚙ Основные») можно указать существующую папку ComfyUI, чтобы использовать уже скачанные модели и LoRA без дублирования на диске."""
    ) if is_ru else (
        f"""AM-Studio {app_version} — User Guide

Native studio for local image generation, photo restoration, and upscaling powered by stable-diffusion.cpp (Vulkan / Metal / CPU) with zero Python or PyTorch.

1. 3-STEP QUICK START (FOR BEGINNERS)
• Step 1 — Download a model: click the red «Download models…» button at the top left. Pick FLUX.2 Klein 4B or Z-Image-Turbo 6B for text-to-image, or Fibo 2.0 Edit Turbo for photo restoration & editing (all required components are downloaded and configured automatically).
• Step 2 — Choose a mode: under «MODE», pick «Create» (text-to-image), «Edit» (photo restoration & editing), or «Upscale» (ESRGAN super-resolution without AI redrawing).
• Step 3 — Generate: in «Create» mode, enter a prompt (or pick a saved asset); in «Edit» mode, drop a photo into the window, choose a scenario under «Presets» (e.g., old photo restoration), and click «Generate» (Ctrl+Enter).
• Where results are saved: all generated images appear immediately in the right-hand «OUTPUTS» gallery and are saved to {outputs_dir} (you can set a custom filename prefix and check «Subfolder» above the Generate button).

2. PHOTO UPSCALING («UPSCALE» MODE) & SCALE CALCULATOR (✎)
• Simple 2x / 4x upscaling: switch mode to «Upscale», select a photo, and click «Upscale 2x» or «Upscale 4x» (download an ESRGAN upscaler under «⬇ Models»; no prompt needed).
• Custom Scale Calculator (✎ 1.3x / %): click «✎» next to Resolution (or «✎ Scale ×/%» in Upscale mode) to enter an exact multiplier (0.25x–4.00x / 25%–400%) or target long-side pixels with live megapixels and 300 PPI print size calculation.

3. RESTORATION, INPAINTING MASK & BATCH PROCESSING
• Built-in presets: pick a scenario under «Presets» (face-preserving restoration, B&W colorization, object removal, Uncrop outpainting). Custom presets also save your active LoRAs and weights («+ Save preset»).
• Multi-reference images: after loading a main photo, attach «+ Ref 2» and «+ Ref 3» to place subjects into a new scene or combine references.
• Large scans (> 1600 px): check «🧩 HD Tiled Restore» to process high-resolution scans in overlapping tiles while passing the full image as global context.
• Batch folder processing: click «📂 Batch…», pick a folder of images, and click «Generate» (or «Upscale» in Upscale mode) to process the entire folder automatically.
• Comparison & retouching: use «◫ Before / After» (split slider), «◈ Changes» (diff highlight), «🎯 Mask» (paint over a region on the source photo for targeted inpainting), and «🖌 Brush» (softly blend original details back).

4. IMAGE-TO-PROMPT (👁) & PARAMETERS
• Image-to-Prompt (👁): click «👁» above the prompt box to describe any image (PNG, JPEG, WebP) using Qwen3-VL. Type a short focus hint first (e.g., «clothing only» or «pose and camera») to extract only that aspect.
• Steps & CFG: for modern Turbo models (Fibo 2.0, FLUX.2 Klein, Krea 2), keep Steps = 4–6 and CFG = 1.0 (set automatically). For Qwen-Image 2.1, use Steps = 20 and CFG = 4.0.
• Seed & 📌: click «📌» next to Seed to lock a good composition while refining your prompt.
• Shared ComfyUI folder: in Settings («⚙ General»), link an existing ComfyUI folder to reuse models and LoRAs without duplicating files."""
    )
    tb = QtWidgets.QTextBrowser()
    tb.setOpenExternalLinks(True)
    tb.setFrameShape(QtWidgets.QFrame.Shape.NoFrame)
    tb.setStyleSheet("background: transparent; font-size: 13px; line-height: 1.45;")
    lines_out = []
    in_ul = False
    for raw_l in guide.splitlines():
        line = raw_l.strip()
        if not line:
            if in_ul:
                lines_out.append("</ul>")
                in_ul = False
            continue
        if line.startswith("AM-Studio "):
            lines_out.append(f"<div style='font-size:15px;font-weight:700;margin-top:0;margin-bottom:6px;'>{line}</div>")
        elif line[0].isdigit() and ". " in line[:4]:
            if in_ul:
                lines_out.append("</ul>")
                in_ul = False
            lines_out.append(f"<div style='font-size:13.5px;font-weight:700;margin-top:14px;margin-bottom:6px;'>{line}</div>")
        elif line.startswith("• "):
            if not in_ul:
                lines_out.append("<ul style='margin-top:2px;margin-bottom:8px;padding-left:20px;'>")
                in_ul = True
            item = line[2:]
            if ":" in item:
                k, v = item.split(":", 1)
                item = f"<b>{k}:</b>{v}"
            lines_out.append(f"<li style='margin-bottom:6px;'>{item}</li>")
        else:
            if in_ul:
                lines_out.append("</ul>")
                in_ul = False
            lines_out.append(f"<p style='margin-top:4px;margin-bottom:8px;'>{line}</p>")
    if in_ul:
        lines_out.append("</ul>")
    tb.setHtml("".join(lines_out))
    h_lay.addWidget(tb, 1)
    return tab_help
