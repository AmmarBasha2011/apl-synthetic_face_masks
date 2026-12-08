"""مولّد تلقائياً — مكتبة synthetic_face_masks لـ APL.

مكتبة face_mask للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية face_mask، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SYNTHETIC_FACE_MASKS_FUNCS = {
    "فاك_ماسك_كور_داتاسيت_جينيراتور_داتاسيت_إعداد": "face_mask.core.dataset_generator.DatasetConfig",
    "فاك_ماسك_كور_داتاسيت_جينيراتور_داتاسيت_جينيراتور": "face_mask.core.dataset_generator.DatasetGenerator",
    "فاك_ماسك_كور_داتاسيت_جينيراتور_داتاسيت_جينيراتور_جلب_باكجراوند_يماج_باثس": "face_mask.core.dataset_generator.DatasetGenerator.get_background_image_paths",
    "فاك_ماسك_كور_داتاسيت_جينيراتور_داتاسيت_جينيراتور_جلب_فاك_يماج_باثس": "face_mask.core.dataset_generator.DatasetGenerator.get_face_image_paths",
    "فاك_ماسك_كور_داتاسيت_جينيراتور_داتاسيت_جينيراتور_جينيرات_داتاسيت": "face_mask.core.dataset_generator.DatasetGenerator.generate_dataset",
    "فاك_ماسك_كور_داتاسيت_جينيراتور_داتاسيت_جينيراتور_جينيرات_ريبورت": "face_mask.core.dataset_generator.DatasetGenerator.generate_report",
    "فاك_ماسك_كور_داتاسيت_جينيراتور_داتاسيت_جينيراتور_جينيرات_ميكسيد_يماجيس": "face_mask.core.dataset_generator.DatasetGenerator.generate_mixed_images",
    "فاك_ماسك_كور_داتاسيت_جينيراتور_داتاسيت_جينيراتور_جينيرات_نورمال_يماج": "face_mask.core.dataset_generator.DatasetGenerator.generate_normal_image",
    "فاك_ماسك_كور_داتاسيت_جينيراتور_داتاسيت_جينيراتور_فاليدات_داتاسيت": "face_mask.core.dataset_generator.DatasetGenerator.validate_dataset",
    "فاك_ماسك_كور_فاك_بروسيسور_فاك_بروسيسور": "face_mask.core.face_processor.FaceProcessor",
    "فاك_ماسك_كور_فاك_بروسيسور_فاك_بروسيسور_بروسيس_يماج": "face_mask.core.face_processor.FaceProcessor.process_image",
    "فاك_ماسك_كور_فاك_بروسيسور_فاك_بروسيسور_جلب_كل_ريجيون_لاندماركس": "face_mask.core.face_processor.FaceProcessor.get_all_region_landmarks",
    "فاك_ماسك_كور_فاك_بروسيسور_فاك_بروسيسور_دراو_لاندماركس": "face_mask.core.face_processor.FaceProcessor.draw_landmarks",
    "فاك_ماسك_كور_فاك_بروسيسور_فاك_بروسيسور_فاليدات_فاك_ديتيكتيون": "face_mask.core.face_processor.FaceProcessor.validate_face_detection",
    "فاك_ماسك_كور_فاك_بروسيسور_فاك_بروسيسور_كالكولات_ريجيون_باراميتيرس": "face_mask.core.face_processor.FaceProcessor.calculate_region_parameters",
    "فاك_ماسك_كور_فاك_بروسيسور_فاك_بروسيسور_يكستراكت_ريجيون_لاندماركس": "face_mask.core.face_processor.FaceProcessor.extract_region_landmarks",
    "فاك_ماسك_كور_ماسك_جينيراتور_ريجيون_ماسك": "face_mask.core.mask_generator.RegionMask",
    "فاك_ماسك_كور_ماسك_جينيراتور_ماسك_جينيراتور": "face_mask.core.mask_generator.MaskGenerator",
    "فاك_ماسك_كور_ماسك_جينيراتور_ماسك_جينيراتور_إنشاء_ريجيون_ماسك": "face_mask.core.mask_generator.MaskGenerator.create_region_mask",
    "فاك_ماسك_كور_ماسك_جينيراتور_ماسك_جينيراتور_إنشاء_ريكتانجل_ماسك": "face_mask.core.mask_generator.MaskGenerator.create_rectangle_mask",
    "فاك_ماسك_كور_ماسك_جينيراتور_ماسك_جينيراتور_إنشاء_يليبس_ماسك": "face_mask.core.mask_generator.MaskGenerator.create_ellipse_mask",
    "فاك_ماسك_كور_ماسك_جينيراتور_ماسك_جينيراتور_جلب_ريجيون_باراميتيرس": "face_mask.core.mask_generator.MaskGenerator.get_region_parameters",
    "فاك_ماسك_كور_ماسك_جينيراتور_ماسك_جينيراتور_جينيرات_فاك_ماسكس": "face_mask.core.mask_generator.MaskGenerator.generate_face_masks",
    "فاك_ماسك_كور_ماسك_جينيراتور_ماسك_جينيراتور_ساف_ماسكس": "face_mask.core.mask_generator.MaskGenerator.save_masks",
    "فاك_ماسك_كور_ماسك_جينيراتور_ماسك_جينيراتور_فيسواليز_ريجيونس": "face_mask.core.mask_generator.MaskGenerator.visualize_regions",
    "فاك_ماسك_كور_يماج_ميكسير_ميكس_نتيجة": "face_mask.core.image_mixer.MixResult",
    "فاك_ماسك_كور_يماج_ميكسير_يماج_ميكسير": "face_mask.core.image_mixer.ImageMixer",
    "فاك_ماسك_كور_يماج_ميكسير_يماج_ميكسير_بروسيس_باكجراوند_ريجيون": "face_mask.core.image_mixer.ImageMixer.process_background_region",
    "فاك_ماسك_كور_يماج_ميكسير_يماج_ميكسير_بروسيس_ريجيون_ميكسينج": "face_mask.core.image_mixer.ImageMixer.process_region_mixing",
    "فاك_ماسك_كور_يماج_ميكسير_يماج_ميكسير_بليند_ريجيونس": "face_mask.core.image_mixer.ImageMixer.blend_regions",
    "فاك_ماسك_كور_يماج_ميكسير_يماج_ميكسير_ساف_ميكسيد_يماجيس": "face_mask.core.image_mixer.ImageMixer.save_mixed_images",
    "فاك_ماسك_كور_يماج_ميكسير_يماج_ميكسير_سكال_يماج_اند_ماسك": "face_mask.core.image_mixer.ImageMixer.scale_image_and_mask",
    "فاك_ماسك_كور_يماج_ميكسير_يماج_ميكسير_كالكولات_سكال_فاكتورس": "face_mask.core.image_mixer.ImageMixer.calculate_scale_factors",
    "فاك_ماسك_كور_يماج_ميكسير_يماج_ميكسير_ميكس_يماجيس": "face_mask.core.image_mixer.ImageMixer.mix_images",
    "فاك_ماسك_وتيلس_ديسبلي_وتيلس_ديسبلي_عينة_فروم_سوبفولديرس": "face_mask.utils.display_utils.display_sample_from_subfolders",
    "فاك_ماسك_وتيلس_ديسبلي_وتيلس_ديسبلي_عينة_يماجيس": "face_mask.utils.display_utils.display_sample_images",
    "فاك_ماسك_وتيلس_ديسبلي_وتيلس_عدد_يماجيس_ين_سوبفولديرس": "face_mask.utils.display_utils.count_images_in_subfolders",
    "فاك_ماسك_وتيلس_كوكو_وتيلس_COCO_وتيلس": "face_mask.utils.coco_utils.COCOUtils",
    "فاك_ماسك_وتيلس_كوكو_وتيلس_COCO_وتيلس_إنشاء_كوكو_داتاسيت": "face_mask.utils.coco_utils.COCOUtils.create_coco_dataset",
    "فاك_ماسك_وتيلس_كوكو_وتيلس_COCO_وتيلس_جينيرات_كوكو_انوتاتيونس": "face_mask.utils.coco_utils.COCOUtils.generate_coco_annotations",
    "فاك_ماسك_وتيلس_كوكو_وتيلس_COCO_وتيلس_جينيرات_وبجيكت_انوتاتيون": "face_mask.utils.coco_utils.COCOUtils.generate_object_annotation",
    "فاك_ماسك_وتيلس_كوكو_وتيلس_COCO_وتيلس_جينيرات_يماج_انوتاتيون": "face_mask.utils.coco_utils.COCOUtils.generate_image_annotation",
    "فاك_ماسك_وتيلس_كوكو_وتيلس_COCO_وتيلس_ساف_كوكو_انوتاتيونس": "face_mask.utils.coco_utils.COCOUtils.save_coco_annotations",
    "فاك_ماسك_وتيلس_كوكو_وتيلس_COCO_وتيلس_فاليدات_كوكو_داتاسيت": "face_mask.utils.coco_utils.COCOUtils.validate_coco_dataset",
    "فاك_ماسك_وتيلس_كوكو_وتيلس_COCO_وتيلس_قسّم_كوكو_داتاسيت": "face_mask.utils.coco_utils.COCOUtils.split_coco_dataset",
    "فاك_ماسك_وتيلس_كوكو_وتيلس_COCO_وتيلس_ميرج_كوكو_داتاسيتس": "face_mask.utils.coco_utils.COCOUtils.merge_coco_datasets",
    "فاك_ماسك_وتيلس_كوكو_وتيلس_داتاسيت_ميتريكس": "face_mask.utils.coco_utils.DatasetMetrics",
    "فاك_ماسك_وتيلس_كوكو_وتيلس_داتاسيت_ميتريكس_اناليز_داتاسيت": "face_mask.utils.coco_utils.DatasetMetrics.analyze_dataset",
    "فاك_ماسك_وتيلس_كوكو_وتيلس_داتاسيت_ميتريكس_جينيرات_داتاسيت_ريبورت": "face_mask.utils.coco_utils.DatasetMetrics.generate_dataset_report",
    "فاك_ماسك_وتيلس_يماج_وتيلس_جيوميتري_وتيلس": "face_mask.utils.image_utils.GeometryUtils",
    "فاك_ماسك_وتيلس_يماج_وتيلس_جيوميتري_وتيلس_كالكولات_ريكتانجل_باراميتيرس": "face_mask.utils.image_utils.GeometryUtils.calculate_rectangle_parameters",
    "فاك_ماسك_وتيلس_يماج_وتيلس_جيوميتري_وتيلس_كالكولات_يليبس_باراميتيرس": "face_mask.utils.image_utils.GeometryUtils.calculate_ellipse_parameters",
    "فاك_ماسك_وتيلس_يماج_وتيلس_يماج_وتيلس": "face_mask.utils.image_utils.ImageUtils",
    "فاك_ماسك_وتيلس_يماج_وتيلس_يماج_وتيلس_إنشاء_بلوريد_ماسك": "face_mask.utils.image_utils.ImageUtils.create_blurred_mask",
    "فاك_ماسك_وتيلس_يماج_وتيلس_يماج_وتيلس_اوجمينت_يماج": "face_mask.utils.image_utils.ImageUtils.augment_image",
    "فاك_ماسك_وتيلس_يماج_وتيلس_يماج_وتيلس_جلب_ديستانك": "face_mask.utils.image_utils.ImageUtils.get_distance",
    "فاك_ماسك_وتيلس_يماج_وتيلس_يماج_وتيلس_ريسيز_يماج_ويث_اسبيكت": "face_mask.utils.image_utils.ImageUtils.resize_image_with_aspect",
    "فاك_ماسك_وتيلس_يماج_وتيلس_يماج_وتيلس_سطر_تقاطع": "face_mask.utils.image_utils.ImageUtils.line_intersection",
    "فاك_ماسك_وتيلس_يماج_وتيلس_يماج_وتيلس_كروب_يماج": "face_mask.utils.image_utils.ImageUtils.crop_image",
    "فاك_ماسك_وتيلس_يماج_وتيلس_يماج_وتيلس_كونديتيونال_عشوائي_رقم": "face_mask.utils.image_utils.ImageUtils.conditional_random_number",
    "فاك_ماسك_وتيلس_يماج_وتيلس_يماج_وتيلس_لاندمارك_إلى_بتس": "face_mask.utils.image_utils.ImageUtils.landmark_to_pts",
}

SYNTHETIC_FACE_MASKS_CONSTS = {
}

IMPORT_MODULES = ['face_mask', 'face_mask.core.dataset_generator', 'face_mask.core.face_processor', 'face_mask.core.image_mixer', 'face_mask.core.mask_generator', 'face_mask.utils.coco_utils', 'face_mask.utils.display_utils', 'face_mask.utils.image_utils']
IMPORT_CHECK = r"(?<![\w.])(?:face_mask)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SYNTHETIC_FACE_MASKS_HELP = [
    "# synthetic_face_masks - مكتبة face_mask للغة APL",
]

_SYNTHETIC_FACE_MASKS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _synthetic_face_masks_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SYNTHETIC_FACE_MASKS_CONSTS:
        return SYNTHETIC_FACE_MASKS_CONSTS[word]
    if word in SYNTHETIC_FACE_MASKS_FUNCS:
        return SYNTHETIC_FACE_MASKS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SYNTHETIC_FACE_MASKS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SYNTHETIC_FACE_MASKS_TOKEN.sub(_synthetic_face_masks_replace, text)
