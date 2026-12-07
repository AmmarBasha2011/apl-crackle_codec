"""مولّد تلقائياً — مكتبة crackle_codec لـ APL.

مكتبة crackle للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية crackle، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CRACKLE_CODEC_FUNCS = {
    "كراكل_اري_تشيك_باوندس": "crackle.array.check_bounds",
    "كراكل_اري_ريفي_سليسيس": "crackle.array.reify_slices",
    "كراكل_اري_قيّد": "crackle.array.clamp",
    "كراكل_اري_كراكل_اري": "crackle.array.CrackleArray",
    "كراكل_اري_كراكل_اري_أدنى": "crackle.array.CrackleArray.min",
    "كراكل_اري_كراكل_اري_أقصى": "crackle.array.CrackleArray.max",
    "كراكل_اري_كراكل_اري_أي": "crackle.array.CrackleArray.any",
    "كراكل_اري_كراكل_اري_إلى_باركويت": "crackle.array.CrackleArray.to_parquet",
    "كراكل_اري_كراكل_اري_إنشاء": "crackle.array.CrackleArray.create",
    "كراكل_اري_كراكل_اري_ابلي_بيناري_ماسك": "crackle.array.CrackleArray.apply_binary_mask",
    "كراكل_اري_كراكل_اري_اري_يكوال": "crackle.array.CrackleArray.array_equal",
    "كراكل_اري_كراكل_اري_استيب": "crackle.array.CrackleArray.astype",
    "كراكل_اري_كراكل_اري_اسفورتراناري": "crackle.array.CrackleArray.asfortranarray",
    "كراكل_اري_كراكل_اري_اسكونتيجواوساري": "crackle.array.CrackleArray.ascontiguousarray",
    "كراكل_اري_كراكل_اري_انسخ": "crackle.array.CrackleArray.copy",
    "كراكل_اري_كراكل_اري_باوندينج_بوكسيس": "crackle.array.CrackleArray.bounding_boxes",
    "كراكل_اري_كراكل_اري_بوينت_كلاود": "crackle.array.CrackleArray.point_cloud",
    "كراكل_اري_كراكل_اري_ديكومبريس": "crackle.array.CrackleArray.decompress",
    "كراكل_اري_كراكل_اري_ريفيت": "crackle.array.CrackleArray.refit",
    "كراكل_اري_كراكل_اري_ريكومبريس": "crackle.array.CrackleArray.recompress",
    "كراكل_اري_كراكل_اري_ريماب": "crackle.array.CrackleArray.remap",
    "كراكل_اري_كراكل_اري_رينومبير": "crackle.array.CrackleArray.renumber",
    "كراكل_اري_كراكل_اري_زرانج": "crackle.array.CrackleArray.zrange",
    "كراكل_اري_كراكل_اري_ساف": "crackle.array.CrackleArray.save",
    "كراكل_اري_كراكل_اري_سيجنيد_ديستانك_إلى_باونداري": "crackle.array.CrackleArray.signed_distance_to_boundary",
    "كراكل_اري_كراكل_اري_سيليكت_ينكلوسيد_بوينتس": "crackle.array.CrackleArray.select_enclosed_points",
    "كراكل_اري_كراكل_اري_سينترويدس": "crackle.array.CrackleArray.centroids",
    "كراكل_اري_كراكل_اري_فوكسيل_كاونتس": "crackle.array.CrackleArray.voxel_counts",
    "كراكل_اري_كراكل_اري_فوكسيل_كونيكتيفيتي_جراف": "crackle.array.CrackleArray.voxel_connectivity_graph",
    "كراكل_اري_كراكل_اري_فيوير": "crackle.array.CrackleArray.viewer",
    "كراكل_اري_كراكل_اري_كل": "crackle.array.CrackleArray.all",
    "كراكل_اري_كراكل_اري_كونتاكتس": "crackle.array.CrackleArray.contacts",
    "كراكل_اري_كراكل_اري_كوندينس": "crackle.array.CrackleArray.condense",
    "كراكل_اري_كراكل_اري_كونيكتيد_كومبونينتس": "crackle.array.CrackleArray.connected_components",
    "كراكل_اري_كراكل_اري_لابيلس": "crackle.array.CrackleArray.labels",
    "كراكل_اري_كراكل_اري_ماسك": "crackle.array.CrackleArray.mask",
    "كراكل_اري_كراكل_اري_ماسك_يكسيبت": "crackle.array.CrackleArray.mask_except",
    "كراكل_اري_كراكل_اري_نمط_بولينج_2_كس_2_كس_1": "crackle.array.CrackleArray.mode_pooling_2x2x1",
    "كراكل_اري_كراكل_اري_نوم_لابيلس": "crackle.array.CrackleArray.num_labels",
    "كراكل_اري_كراكل_اري_نومبي": "crackle.array.CrackleArray.numpy",
    "كراكل_اري_كراكل_اري_هيدير": "crackle.array.CrackleArray.header",
    "كراكل_اري_كراكل_اري_يتش": "crackle.array.CrackleArray.each",
    "كراكل_اري_كراكل_اري_يحتوي_مدى": "crackle.array.CrackleArray.contains_range",
    "كراكل_اري_كراكل_اري_يدج_لابيلس": "crackle.array.CrackleArray.edge_labels",
    "كراكل_اري_كراكل_ريموت_اري": "crackle.array.CrackleRemoteArray",
    "كراكل_اري_كراكل_ريموت_اري_فيتش_ز_فهرس_لابيلس_ماركوف_موديل": "crackle.array.CrackleRemoteArray.fetch_z_index_labels_markov_model",
    "كراكل_اري_كراكل_ريموت_اري_فيتش_كراك_كود": "crackle.array.CrackleRemoteArray.fetch_crack_code",
    "كراكل_اري_كراكل_ريموت_اري_فيتش_كل_لابيلس": "crackle.array.CrackleRemoteArray.fetch_all_labels",
    "كراكل_اري_كراكل_ريموت_اري_فيتش_ماركوف_موديل": "crackle.array.CrackleRemoteArray.fetch_markov_model",
    "كراكل_اري_كراكل_ريموت_اري_لابيلس": "crackle.array.CrackleRemoteArray.labels",
    "كراكل_اري_كراكل_ريموت_اري_نوم_لابيلس": "crackle.array.CrackleRemoteArray.num_labels",
    "كراكل_كوديك_إلى_باركويت": "crackle.codec.to_parquet",
    "كراكل_كوديك_باكجراوند_كولور": "crackle.codec.background_color",
    "كراكل_كوديك_باوندينج_بوكسيس": "crackle.codec.bounding_boxes",
    "كراكل_كوديك_بوك": "crackle.codec.boc",
    "كراكل_كوديك_بوينت_كلاود": "crackle.codec.point_cloud",
    "كراكل_كوديك_تشيك": "crackle.codec.check",
    "كراكل_كوديك_جريد_فهرس": "crackle.codec.grid_index",
    "كراكل_كوديك_ديكود_بينس": "crackle.codec.decode_pins",
    "كراكل_كوديك_ديكود_فلات_لابيلس": "crackle.codec.decode_flat_labels",
    "كراكل_كوديك_ديكود_كوندينسيد_بينس": "crackle.codec.decode_condensed_pins",
    "كراكل_كوديك_ديكود_كوندينسيد_بينس_كومبونينتس": "crackle.codec.decode_condensed_pins_components",
    "كراكل_كوديك_ديكومبريس": "crackle.codec.decompress",
    "كراكل_كوديك_ديكومبريس_بيناري_يماج": "crackle.codec.decompress_binary_image",
    "كراكل_كوديك_ديكومبريس_مدى": "crackle.codec.decompress_range",
    "كراكل_كوديك_راو_لابيلس": "crackle.codec.raw_labels",
    "كراكل_كوديك_رينكود": "crackle.codec.reencode",
    "كراكل_كوديك_ز_مدى_فور_لابيل": "crackle.codec.z_range_for_label",
    "كراكل_كوديك_ز_مدى_فور_لابيل_فلات": "crackle.codec.z_range_for_label_flat",
    "كراكل_كوديك_ز_مدى_فور_لابيل_كوندينسيد_بينس": "crackle.codec.z_range_for_label_condensed_pins",
    "كراكل_كوديك_سينترويدس": "crackle.codec.centroids",
    "كراكل_كوديك_فوكسيل_كاونتس": "crackle.codec.voxel_counts",
    "كراكل_كوديك_كراك_كركس": "crackle.codec.crack_crcs",
    "كراكل_كوديك_كراك_كوديس": "crackle.codec.crack_codes",
    "كراكل_كوديك_كومبريس": "crackle.codec.compress",
    "كراكل_كوديك_كومبونينت_لينجثس": "crackle.codec.component_lengths",
    "كراكل_كوديك_كومبونينتس": "crackle.codec.components",
    "كراكل_كوديك_كوندينس_فريد": "crackle.codec.condense_unique",
    "كراكل_كوديك_لابيلس": "crackle.codec.labels",
    "كراكل_كوديك_لابيلس_فور_ز_مدى": "crackle.codec.labels_for_z_range",
    "كراكل_كوديك_لابيلس_كرك": "crackle.codec.labels_crc",
    "كراكل_كوديك_نبيتيس": "crackle.codec.nbytes",
    "كراكل_كوديك_نوم_لابيلس": "crackle.codec.num_labels",
    "كراكل_كوديك_نوم_لابيلس_راو": "crackle.codec.num_labels_raw",
    "كراكل_كوديك_هيدير": "crackle.codec.header",
    "كراكل_كوديك_وك": "crackle.codec.ok",
    "كراكل_كوديك_يتش": "crackle.codec.each",
    "كراكل_كوديك_يحتوي": "crackle.codec.contains",
    "كراكل_كوديك_يحتوي_مدى": "crackle.codec.contains_range",
    "كراكل_كوديك_يكستراكت_مفاتيح": "crackle.codec.extract_keys",
    "كراكل_كومبريسا": "crackle.compressa",
    "كراكل_ليب_باك_بيتس": "crackle.lib.pack_bits",
    "كراكل_ليب_كرك_32_ك": "crackle.lib.crc32c",
    "كراكل_ليب_كومبوت_بيت_ويدث": "crackle.lib.compute_byte_width",
    "كراكل_ليب_كومبوت_دتيب": "crackle.lib.compute_dtype",
    "كراكل_ليب_ونباك_بيتس": "crackle.lib.unpack_bits",
    "كراكل_ليب_يتزينجير_رتّب": "crackle.lib.eytzinger_sort",
    "كراكل_ليب_يتزينجير_رتّب_هيلبير": "crackle.lib.eytzinger_sort_helper",
    "كراكل_هيديرس_فورمات_خطأ": "crackle.headers.FormatError",
    "كراكل_هيديرس_كراك_فورمات": "crackle.headers.CrackFormat",
    "كراكل_هيديرس_كراكل_هيدير": "crackle.headers.CrackleHeader",
    "كراكل_هيديرس_كراكل_هيدير_بين_فهرس_ويدث": "crackle.headers.CrackleHeader.pin_index_width",
    "كراكل_هيديرس_كراكل_هيدير_توبيتيس": "crackle.headers.CrackleHeader.tobytes",
    "كراكل_هيديرس_كراكل_هيدير_ديبث_ويدث": "crackle.headers.CrackleHeader.depth_width",
    "كراكل_هيديرس_كراكل_هيدير_ديتيلس": "crackle.headers.CrackleHeader.details",
    "كراكل_هيديرس_كراكل_هيدير_ز_فهرس_ويدث": "crackle.headers.CrackleHeader.z_index_width",
    "كراكل_هيديرس_كراكل_هيدير_فرومبيتيس": "crackle.headers.CrackleHeader.frombytes",
    "كراكل_هيديرس_كراكل_هيدير_فهرس_ويدث": "crackle.headers.CrackleHeader.index_width",
    "كراكل_هيديرس_كراكل_هيدير_فوكسيلس": "crackle.headers.CrackleHeader.voxels",
    "كراكل_هيديرس_كراكل_هيدير_كومبوت_كرك": "crackle.headers.CrackleHeader.compute_crc",
    "كراكل_هيديرس_كراكل_هيدير_كومبونينت_ويدث": "crackle.headers.CrackleHeader.component_width",
    "كراكل_هيديرس_كراكل_هيدير_نوم_جريدس": "crackle.headers.CrackleHeader.num_grids",
    "كراكل_هيديرس_كرك_8": "crackle.headers.crc8",
    "كراكل_هيديرس_لابيل_فورمات": "crackle.headers.LabelFormat",
    "كراكل_وبيراتيونس_أدنى": "crackle.operations.min",
    "كراكل_وبيراتيونس_أضف_سكالار": "crackle.operations.add_scalar",
    "كراكل_وبيراتيونس_أقصى": "crackle.operations.max",
    "كراكل_وبيراتيونس_ابلي_بيناري_ماسك": "crackle.operations.apply_binary_mask",
    "كراكل_وبيراتيونس_اري_يكوال": "crackle.operations.array_equal",
    "كراكل_وبيراتيونس_استيب": "crackle.operations.astype",
    "كراكل_وبيراتيونس_اسفورتراناري": "crackle.operations.asfortranarray",
    "كراكل_وبيراتيونس_اسكونتيجواوساري": "crackle.operations.ascontiguousarray",
    "كراكل_وبيراتيونس_بيتويس_اند_سكالار": "crackle.operations.bitwise_and_scalar",
    "كراكل_وبيراتيونس_بيتويس_ور_سكالار": "crackle.operations.bitwise_or_scalar",
    "كراكل_وبيراتيونس_بيناري_وبيراتور": "crackle.operations.binary_operator",
    "كراكل_وبيراتيونس_ترويديف_سكالار": "crackle.operations.truediv_scalar",
    "كراكل_وبيراتيونس_جت_سكالار": "crackle.operations.gt_scalar",
    "كراكل_وبيراتيونس_جت_سكالار_2": "crackle.operations.gte_scalar",
    "كراكل_وبيراتيونس_رشيفت_سكالار": "crackle.operations.rshift_scalar",
    "كراكل_وبيراتيونس_ريفيت": "crackle.operations.refit",
    "كراكل_وبيراتيونس_ريكومبريس": "crackle.operations.recompress",
    "كراكل_وبيراتيونس_ريماب": "crackle.operations.remap",
    "كراكل_وبيراتيونس_رينومبير": "crackle.operations.renumber",
    "كراكل_وبيراتيونس_زسبليت": "crackle.operations.zsplit",
    "كراكل_وبيراتيونس_زستاك": "crackle.operations.zstack",
    "كراكل_وبيراتيونس_زشاتير": "crackle.operations.zshatter",
    "كراكل_وبيراتيونس_زيروس": "crackle.operations.zeros",
    "كراكل_وبيراتيونس_ستروكتور_يكوال": "crackle.operations.structure_equal",
    "كراكل_وبيراتيونس_سكاتيريد_بوينتس": "crackle.operations.scattered_points",
    "كراكل_وبيراتيونس_سوبتراكت_سكالار": "crackle.operations.subtract_scalar",
    "كراكل_وبيراتيونس_سيجنيد_ديستانك_إلى_باونداري": "crackle.operations.signed_distance_to_boundary",
    "كراكل_وبيراتيونس_سيليكت_ينكلوسيد_بوينتس": "crackle.operations.select_enclosed_points",
    "كراكل_وبيراتيونس_فلورديف_سكالار": "crackle.operations.floordiv_scalar",
    "كراكل_وبيراتيونس_فوكسيل_كونيكتيفيتي_جراف": "crackle.operations.voxel_connectivity_graph",
    "كراكل_وبيراتيونس_فول": "crackle.operations.full",
    "كراكل_وبيراتيونس_كسور_سكالار": "crackle.operations.xor_scalar",
    "كراكل_وبيراتيونس_كومبونينت_طبّق": "crackle.operations.component_map",
    "كراكل_وبيراتيونس_كونتاكتس": "crackle.operations.contacts",
    "كراكل_وبيراتيونس_كونيكتيد_كومبونينتس": "crackle.operations.connected_components",
    "كراكل_وبيراتيونس_لت_سكالار": "crackle.operations.lt_scalar",
    "كراكل_وبيراتيونس_لت_سكالار_2": "crackle.operations.lte_scalar",
    "كراكل_وبيراتيونس_لشيفت_سكالار": "crackle.operations.lshift_scalar",
    "كراكل_وبيراتيونس_ماسك": "crackle.operations.mask",
    "كراكل_وبيراتيونس_ماسك_يكسيبت": "crackle.operations.mask_except",
    "كراكل_وبيراتيونس_مود_سكالار": "crackle.operations.mod_scalar",
    "كراكل_وبيراتيونس_مولتيبلي_سكالار": "crackle.operations.multiply_scalar",
    "كراكل_وبيراتيونس_نمط_بولينج_2_كس_2_كس_1": "crackle.operations.mode_pooling_2x2x1",
    "كراكل_وبيراتيونس_نيق_سكالار": "crackle.operations.neq_scalar",
    "كراكل_وبيراتيونس_وبيراتور": "crackle.operations.operator",
    "كراكل_وبيراتيونس_ونيس": "crackle.operations.ones",
    "كراكل_وبيراتيونس_يدج_لابيلس": "crackle.operations.edge_labels",
    "كراكل_وبيراتيونس_يق_سكالار": "crackle.operations.eq_scalar",
    "كراكل_وتيل_الود": "crackle.util.aload",
    "كراكل_وتيل_بلود": "crackle.util.bload",
    "كراكل_وتيل_حمّل": "crackle.util.load",
    "كراكل_وتيل_حمّل_أي": "crackle.util.load_any",
    "كراكل_وتيل_حمّل_نوم_لابيلس": "crackle.util.load_num_labels",
    "كراكل_وتيل_حمّل_نومبي": "crackle.util.load_numpy",
    "كراكل_وتيل_حمّل_هيدير": "crackle.util.load_header",
    "كراكل_وتيل_رلود": "crackle.util.rload",
    "كراكل_وتيل_ساف": "crackle.util.save",
    "كراكل_وتيل_ساف_تيف": "crackle.util.save_tiff",
    "كراكل_وتيل_ساف_كومبريسو": "crackle.util.save_compresso",
    "كراكل_وتيل_ساف_نرد": "crackle.util.save_nrrd",
    "كراكل_وتيل_ساف_نومبي": "crackle.util.save_numpy",
    "كراكل_وتيل_ساف_ني": "crackle.util.save_nii",
    "كراكل_وتيل_نورماليز_ملف_يكست": "crackle.util.normalize_file_ext",
}

CRACKLE_CODEC_CONSTS = {
    "كراكل_هيديرس_كراك_فورمات_بيرميسيبل": "crackle.headers.CrackFormat.PERMISSIBLE",
    "كراكل_هيديرس_كراك_فورمات_يمبيرميسيبل": "crackle.headers.CrackFormat.IMPERMISSIBLE",
    "كراكل_هيديرس_كراكل_هيدير_MAGIC": "crackle.headers.CrackleHeader.MAGIC",
    "كراكل_هيديرس_كراكل_هيدير_فورمات_فيرسيون": "crackle.headers.CrackleHeader.FORMAT_VERSION",
    "كراكل_هيديرس_كراكل_هيدير_هيدير_BYTES": "crackle.headers.CrackleHeader.HEADER_BYTES",
    "كراكل_هيديرس_كراكل_هيدير_هيدير_BYTES_V0": "crackle.headers.CrackleHeader.HEADER_BYTES_V0",
    "كراكل_هيديرس_كراكل_هيدير_هيدير_BYTES_V1": "crackle.headers.CrackleHeader.HEADER_BYTES_V1",
    "كراكل_هيديرس_لابيل_فورمات_FLAT": "crackle.headers.LabelFormat.FLAT",
    "كراكل_هيديرس_لابيل_فورمات_PINS_FIXED_WIDTH": "crackle.headers.LabelFormat.PINS_FIXED_WIDTH",
    "كراكل_هيديرس_لابيل_فورمات_PINS_فاريابل_WIDTH": "crackle.headers.LabelFormat.PINS_VARIABLE_WIDTH",
}

IMPORT_MODULES = ['crackle', 'crackle.array', 'crackle.codec', 'crackle.headers', 'crackle.lib', 'crackle.operations', 'crackle.util']
IMPORT_CHECK = r"(?<![\w.])(?:crackle)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CRACKLE_CODEC_HELP = [
    "# crackle_codec - مكتبة crackle للغة APL",
]

_CRACKLE_CODEC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _crackle_codec_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CRACKLE_CODEC_CONSTS:
        return CRACKLE_CODEC_CONSTS[word]
    if word in CRACKLE_CODEC_FUNCS:
        return CRACKLE_CODEC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CRACKLE_CODEC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CRACKLE_CODEC_TOKEN.sub(_crackle_codec_replace, text)
