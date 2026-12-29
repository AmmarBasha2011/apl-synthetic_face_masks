Last updated: 2026-12-08

# مكتبة synthetic_face_masks للغة APL

مكتبة face_mask للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `face_mask`.

## التثبيت

```
عمار مكتبة تحميل synthetic_face_masks
```

أو من داخل مشروعك:

```apl
استورد face_mask
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `face_mask`، فلازم تكون متسطبة:

```
pip install synthetic-face-masks
```

## الكلمات اللي بتضيفها

**61 عنصراً عربياً** (الدوال: 61، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فاك_ماسك_كور_داتاسيت_جينيراتور_داتاسيت_إعداد` | `face_mask.core.dataset_generator.DatasetConfig` | دالة |
| `فاك_ماسك_كور_داتاسيت_جينيراتور_داتاسيت_جينيراتور` | `face_mask.core.dataset_generator.DatasetGenerator` | دالة |
| `فاك_ماسك_كور_داتاسيت_جينيراتور_داتاسيت_جينيراتور_جلب_باكجراوند_يماج_باثس` | `face_mask.core.dataset_generator.DatasetGenerator.get_background_image_paths` | دالة |
| `فاك_ماسك_كور_داتاسيت_جينيراتور_داتاسيت_جينيراتور_جلب_فاك_يماج_باثس` | `face_mask.core.dataset_generator.DatasetGenerator.get_face_image_paths` | دالة |
| `فاك_ماسك_كور_داتاسيت_جينيراتور_داتاسيت_جينيراتور_جينيرات_داتاسيت` | `face_mask.core.dataset_generator.DatasetGenerator.generate_dataset` | دالة |
| `فاك_ماسك_كور_داتاسيت_جينيراتور_داتاسيت_جينيراتور_جينيرات_ريبورت` | `face_mask.core.dataset_generator.DatasetGenerator.generate_report` | دالة |
| `فاك_ماسك_كور_داتاسيت_جينيراتور_داتاسيت_جينيراتور_جينيرات_ميكسيد_يماجيس` | `face_mask.core.dataset_generator.DatasetGenerator.generate_mixed_images` | دالة |
| `فاك_ماسك_كور_داتاسيت_جينيراتور_داتاسيت_جينيراتور_جينيرات_نورمال_يماج` | `face_mask.core.dataset_generator.DatasetGenerator.generate_normal_image` | دالة |
| `فاك_ماسك_كور_داتاسيت_جينيراتور_داتاسيت_جينيراتور_فاليدات_داتاسيت` | `face_mask.core.dataset_generator.DatasetGenerator.validate_dataset` | دالة |
| `فاك_ماسك_كور_فاك_بروسيسور_فاك_بروسيسور` | `face_mask.core.face_processor.FaceProcessor` | دالة |
| `فاك_ماسك_كور_فاك_بروسيسور_فاك_بروسيسور_بروسيس_يماج` | `face_mask.core.face_processor.FaceProcessor.process_image` | دالة |
| `فاك_ماسك_كور_فاك_بروسيسور_فاك_بروسيسور_جلب_كل_ريجيون_لاندماركس` | `face_mask.core.face_processor.FaceProcessor.get_all_region_landmarks` | دالة |
| `فاك_ماسك_كور_فاك_بروسيسور_فاك_بروسيسور_دراو_لاندماركس` | `face_mask.core.face_processor.FaceProcessor.draw_landmarks` | دالة |
| `فاك_ماسك_كور_فاك_بروسيسور_فاك_بروسيسور_فاليدات_فاك_ديتيكتيون` | `face_mask.core.face_processor.FaceProcessor.validate_face_detection` | دالة |
| `فاك_ماسك_كور_فاك_بروسيسور_فاك_بروسيسور_كالكولات_ريجيون_باراميتيرس` | `face_mask.core.face_processor.FaceProcessor.calculate_region_parameters` | دالة |
| `فاك_ماسك_كور_فاك_بروسيسور_فاك_بروسيسور_يكستراكت_ريجيون_لاندماركس` | `face_mask.core.face_processor.FaceProcessor.extract_region_landmarks` | دالة |
| `فاك_ماسك_كور_ماسك_جينيراتور_ريجيون_ماسك` | `face_mask.core.mask_generator.RegionMask` | دالة |
| `فاك_ماسك_كور_ماسك_جينيراتور_ماسك_جينيراتور` | `face_mask.core.mask_generator.MaskGenerator` | دالة |
| `فاك_ماسك_كور_ماسك_جينيراتور_ماسك_جينيراتور_إنشاء_ريجيون_ماسك` | `face_mask.core.mask_generator.MaskGenerator.create_region_mask` | دالة |
| `فاك_ماسك_كور_ماسك_جينيراتور_ماسك_جينيراتور_إنشاء_ريكتانجل_ماسك` | `face_mask.core.mask_generator.MaskGenerator.create_rectangle_mask` | دالة |
| `فاك_ماسك_كور_ماسك_جينيراتور_ماسك_جينيراتور_إنشاء_يليبس_ماسك` | `face_mask.core.mask_generator.MaskGenerator.create_ellipse_mask` | دالة |
| `فاك_ماسك_كور_ماسك_جينيراتور_ماسك_جينيراتور_جلب_ريجيون_باراميتيرس` | `face_mask.core.mask_generator.MaskGenerator.get_region_parameters` | دالة |
| `فاك_ماسك_كور_ماسك_جينيراتور_ماسك_جينيراتور_جينيرات_فاك_ماسكس` | `face_mask.core.mask_generator.MaskGenerator.generate_face_masks` | دالة |
| `فاك_ماسك_كور_ماسك_جينيراتور_ماسك_جينيراتور_ساف_ماسكس` | `face_mask.core.mask_generator.MaskGenerator.save_masks` | دالة |
| `فاك_ماسك_كور_ماسك_جينيراتور_ماسك_جينيراتور_فيسواليز_ريجيونس` | `face_mask.core.mask_generator.MaskGenerator.visualize_regions` | دالة |
| `فاك_ماسك_كور_يماج_ميكسير_ميكس_نتيجة` | `face_mask.core.image_mixer.MixResult` | دالة |
| `فاك_ماسك_كور_يماج_ميكسير_يماج_ميكسير` | `face_mask.core.image_mixer.ImageMixer` | دالة |
| `فاك_ماسك_كور_يماج_ميكسير_يماج_ميكسير_بروسيس_باكجراوند_ريجيون` | `face_mask.core.image_mixer.ImageMixer.process_background_region` | دالة |
| `فاك_ماسك_كور_يماج_ميكسير_يماج_ميكسير_بروسيس_ريجيون_ميكسينج` | `face_mask.core.image_mixer.ImageMixer.process_region_mixing` | دالة |
| `فاك_ماسك_كور_يماج_ميكسير_يماج_ميكسير_بليند_ريجيونس` | `face_mask.core.image_mixer.ImageMixer.blend_regions` | دالة |
| `فاك_ماسك_كور_يماج_ميكسير_يماج_ميكسير_ساف_ميكسيد_يماجيس` | `face_mask.core.image_mixer.ImageMixer.save_mixed_images` | دالة |
| `فاك_ماسك_كور_يماج_ميكسير_يماج_ميكسير_سكال_يماج_اند_ماسك` | `face_mask.core.image_mixer.ImageMixer.scale_image_and_mask` | دالة |
| `فاك_ماسك_كور_يماج_ميكسير_يماج_ميكسير_كالكولات_سكال_فاكتورس` | `face_mask.core.image_mixer.ImageMixer.calculate_scale_factors` | دالة |
| `فاك_ماسك_كور_يماج_ميكسير_يماج_ميكسير_ميكس_يماجيس` | `face_mask.core.image_mixer.ImageMixer.mix_images` | دالة |
| `فاك_ماسك_وتيلس_ديسبلي_وتيلس_ديسبلي_عينة_فروم_سوبفولديرس` | `face_mask.utils.display_utils.display_sample_from_subfolders` | دالة |
| `فاك_ماسك_وتيلس_ديسبلي_وتيلس_ديسبلي_عينة_يماجيس` | `face_mask.utils.display_utils.display_sample_images` | دالة |
| `فاك_ماسك_وتيلس_ديسبلي_وتيلس_عدد_يماجيس_ين_سوبفولديرس` | `face_mask.utils.display_utils.count_images_in_subfolders` | دالة |
| `فاك_ماسك_وتيلس_كوكو_وتيلس_COCO_وتيلس` | `face_mask.utils.coco_utils.COCOUtils` | دالة |
| `فاك_ماسك_وتيلس_كوكو_وتيلس_COCO_وتيلس_إنشاء_كوكو_داتاسيت` | `face_mask.utils.coco_utils.COCOUtils.create_coco_dataset` | دالة |
| `فاك_ماسك_وتيلس_كوكو_وتيلس_COCO_وتيلس_جينيرات_كوكو_انوتاتيونس` | `face_mask.utils.coco_utils.COCOUtils.generate_coco_annotations` | دالة |
| `فاك_ماسك_وتيلس_كوكو_وتيلس_COCO_وتيلس_جينيرات_وبجيكت_انوتاتيون` | `face_mask.utils.coco_utils.COCOUtils.generate_object_annotation` | دالة |
| `فاك_ماسك_وتيلس_كوكو_وتيلس_COCO_وتيلس_جينيرات_يماج_انوتاتيون` | `face_mask.utils.coco_utils.COCOUtils.generate_image_annotation` | دالة |
| `فاك_ماسك_وتيلس_كوكو_وتيلس_COCO_وتيلس_ساف_كوكو_انوتاتيونس` | `face_mask.utils.coco_utils.COCOUtils.save_coco_annotations` | دالة |
| `فاك_ماسك_وتيلس_كوكو_وتيلس_COCO_وتيلس_فاليدات_كوكو_داتاسيت` | `face_mask.utils.coco_utils.COCOUtils.validate_coco_dataset` | دالة |
| `فاك_ماسك_وتيلس_كوكو_وتيلس_COCO_وتيلس_قسّم_كوكو_داتاسيت` | `face_mask.utils.coco_utils.COCOUtils.split_coco_dataset` | دالة |
| `فاك_ماسك_وتيلس_كوكو_وتيلس_COCO_وتيلس_ميرج_كوكو_داتاسيتس` | `face_mask.utils.coco_utils.COCOUtils.merge_coco_datasets` | دالة |
| `فاك_ماسك_وتيلس_كوكو_وتيلس_داتاسيت_ميتريكس` | `face_mask.utils.coco_utils.DatasetMetrics` | دالة |
| `فاك_ماسك_وتيلس_كوكو_وتيلس_داتاسيت_ميتريكس_اناليز_داتاسيت` | `face_mask.utils.coco_utils.DatasetMetrics.analyze_dataset` | دالة |
| `فاك_ماسك_وتيلس_كوكو_وتيلس_داتاسيت_ميتريكس_جينيرات_داتاسيت_ريبورت` | `face_mask.utils.coco_utils.DatasetMetrics.generate_dataset_report` | دالة |
| `فاك_ماسك_وتيلس_يماج_وتيلس_جيوميتري_وتيلس` | `face_mask.utils.image_utils.GeometryUtils` | دالة |
| `فاك_ماسك_وتيلس_يماج_وتيلس_جيوميتري_وتيلس_كالكولات_ريكتانجل_باراميتيرس` | `face_mask.utils.image_utils.GeometryUtils.calculate_rectangle_parameters` | دالة |
| `فاك_ماسك_وتيلس_يماج_وتيلس_جيوميتري_وتيلس_كالكولات_يليبس_باراميتيرس` | `face_mask.utils.image_utils.GeometryUtils.calculate_ellipse_parameters` | دالة |
| `فاك_ماسك_وتيلس_يماج_وتيلس_يماج_وتيلس` | `face_mask.utils.image_utils.ImageUtils` | دالة |
| `فاك_ماسك_وتيلس_يماج_وتيلس_يماج_وتيلس_إنشاء_بلوريد_ماسك` | `face_mask.utils.image_utils.ImageUtils.create_blurred_mask` | دالة |
| `فاك_ماسك_وتيلس_يماج_وتيلس_يماج_وتيلس_اوجمينت_يماج` | `face_mask.utils.image_utils.ImageUtils.augment_image` | دالة |
| `فاك_ماسك_وتيلس_يماج_وتيلس_يماج_وتيلس_جلب_ديستانك` | `face_mask.utils.image_utils.ImageUtils.get_distance` | دالة |
| `فاك_ماسك_وتيلس_يماج_وتيلس_يماج_وتيلس_ريسيز_يماج_ويث_اسبيكت` | `face_mask.utils.image_utils.ImageUtils.resize_image_with_aspect` | دالة |
| `فاك_ماسك_وتيلس_يماج_وتيلس_يماج_وتيلس_سطر_تقاطع` | `face_mask.utils.image_utils.ImageUtils.line_intersection` | دالة |
| `فاك_ماسك_وتيلس_يماج_وتيلس_يماج_وتيلس_كروب_يماج` | `face_mask.utils.image_utils.ImageUtils.crop_image` | دالة |
| `فاك_ماسك_وتيلس_يماج_وتيلس_يماج_وتيلس_كونديتيونال_عشوائي_رقم` | `face_mask.utils.image_utils.ImageUtils.conditional_random_number` | دالة |
| `فاك_ماسك_وتيلس_يماج_وتيلس_يماج_وتيلس_لاندمارك_إلى_بتس` | `face_mask.utils.image_utils.ImageUtils.landmark_to_pts` | دالة |
