"""مولّد تلقائياً — مكتبة msoffcrypto لـ APL.

فك تشفير أوفيس.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية msoffcrypto، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MSOFFCRYPTO_FUNCS = {
    "إم_إس_أوفيس_كريبتو_فورمات_أساس_أساس_وفيك_ملف": "msoffcrypto.format.base.BaseOfficeFile",
    "إم_إس_أوفيس_كريبتو_فورمات_أساس_أساس_وفيك_ملف_حمّل_مفتاح": "msoffcrypto.format.base.BaseOfficeFile.load_key",
    "إم_إس_أوفيس_كريبتو_فورمات_أساس_أساس_وفيك_ملف_ديكريبت": "msoffcrypto.format.base.BaseOfficeFile.decrypt",
    "إم_إس_أوفيس_كريبتو_فورمات_أساس_أساس_وفيك_ملف_يس_ينكريبتيد": "msoffcrypto.format.base.BaseOfficeFile.is_encrypted",
    "إم_إس_أوفيس_كريبتو_فورمات_بت_97_بت_97_ملف": "msoffcrypto.format.ppt97.Ppt97File",
    "إم_إس_أوفيس_كريبتو_فورمات_بت_97_بت_97_ملف_حمّل_مفتاح": "msoffcrypto.format.ppt97.Ppt97File.load_key",
    "إم_إس_أوفيس_كريبتو_فورمات_بت_97_بت_97_ملف_ديكريبت": "msoffcrypto.format.ppt97.Ppt97File.decrypt",
    "إم_إس_أوفيس_كريبتو_فورمات_بت_97_بت_97_ملف_يس_ينكريبتيد": "msoffcrypto.format.ppt97.Ppt97File.is_encrypted",
    "إم_إس_أوفيس_كريبتو_فورمات_بت_97_بيرسيست_ديريكتوري_اتوم": "msoffcrypto.format.ppt97.PersistDirectoryAtom",
    "إم_إس_أوفيس_كريبتو_فورمات_بت_97_بيرسيست_ديريكتوري_ينتري": "msoffcrypto.format.ppt97.PersistDirectoryEntry",
    "إم_إس_أوفيس_كريبتو_فورمات_بت_97_ريكورد_هيدير": "msoffcrypto.format.ppt97.RecordHeader",
    "إم_إس_أوفيس_كريبتو_فورمات_بت_97_كورينت_وسير": "msoffcrypto.format.ppt97.CurrentUser",
    "إم_إس_أوفيس_كريبتو_فورمات_بت_97_كورينت_وسير_اتوم": "msoffcrypto.format.ppt97.CurrentUserAtom",
    "إم_إس_أوفيس_كريبتو_فورمات_بت_97_كونستروكت_بيرسيستوبجيكتديريكتوري": "msoffcrypto.format.ppt97.construct_persistobjectdirectory",
    "إم_إس_أوفيس_كريبتو_فورمات_بت_97_وسير_يديت_اتوم": "msoffcrypto.format.ppt97.UserEditAtom",
    "إم_إس_أوفيس_كريبتو_فورمات_دوك_97_دوك_97_ملف": "msoffcrypto.format.doc97.Doc97File",
    "إم_إس_أوفيس_كريبتو_فورمات_دوك_97_دوك_97_ملف_حمّل_مفتاح": "msoffcrypto.format.doc97.Doc97File.load_key",
    "إم_إس_أوفيس_كريبتو_فورمات_دوك_97_دوك_97_ملف_ديكريبت": "msoffcrypto.format.doc97.Doc97File.decrypt",
    "إم_إس_أوفيس_كريبتو_فورمات_دوك_97_دوك_97_ملف_يس_ينكريبتيد": "msoffcrypto.format.doc97.Doc97File.is_encrypted",
    "إم_إس_أوفيس_كريبتو_فورمات_دوك_97_فيب_أساس": "msoffcrypto.format.doc97.FibBase",
    "إم_إس_أوفيس_كريبتو_فورمات_كسلس_97_كسلس_97_ملف": "msoffcrypto.format.xls97.Xls97File",
    "إم_إس_أوفيس_كريبتو_فورمات_كسلس_97_كسلس_97_ملف_حمّل_مفتاح": "msoffcrypto.format.xls97.Xls97File.load_key",
    "إم_إس_أوفيس_كريبتو_فورمات_كسلس_97_كسلس_97_ملف_ديكريبت": "msoffcrypto.format.xls97.Xls97File.decrypt",
    "إم_إس_أوفيس_كريبتو_فورمات_كسلس_97_كسلس_97_ملف_يس_ينكريبتيد": "msoffcrypto.format.xls97.Xls97File.is_encrypted",
    "إم_إس_أوفيس_كريبتو_فورمات_وكسمل_OOXML_ملف": "msoffcrypto.format.ooxml.OOXMLFile",
    "إم_إس_أوفيس_كريبتو_فورمات_وكسمل_OOXML_ملف_حمّل_مفتاح": "msoffcrypto.format.ooxml.OOXMLFile.load_key",
    "إم_إس_أوفيس_كريبتو_فورمات_وكسمل_OOXML_ملف_ديكريبت": "msoffcrypto.format.ooxml.OOXMLFile.decrypt",
    "إم_إس_أوفيس_كريبتو_فورمات_وكسمل_OOXML_ملف_يس_ينكريبتيد": "msoffcrypto.format.ooxml.OOXMLFile.is_encrypted",
    "إم_إس_أوفيس_كريبتو_فورمات_وكسمل_OOXML_ملف_ينكريبت": "msoffcrypto.format.ooxml.OOXMLFile.encrypt",
    "إم_إس_أوفيس_كريبتو_ميثود_رك_4_دوكومينت_RC_4": "msoffcrypto.method.rc4.DocumentRC4",
    "إم_إس_أوفيس_كريبتو_ميثود_رك_4_دوكومينت_RC_4_ديكريبت": "msoffcrypto.method.rc4.DocumentRC4.decrypt",
    "إم_إس_أوفيس_كريبتو_ميثود_رك_4_دوكومينت_RC_4_فيريفيبو": "msoffcrypto.method.rc4.DocumentRC4.verifypw",
    "إم_إس_أوفيس_كريبتو_ميثود_رك_4_كريبتوبي_دوكومينت_RC_4_كريبتو_API": "msoffcrypto.method.rc4_cryptoapi.DocumentRC4CryptoAPI",
    "إم_إس_أوفيس_كريبتو_ميثود_رك_4_كريبتوبي_دوكومينت_RC_4_كريبتو_API_ديكريبت": "msoffcrypto.method.rc4_cryptoapi.DocumentRC4CryptoAPI.decrypt",
    "إم_إس_أوفيس_كريبتو_ميثود_رك_4_كريبتوبي_دوكومينت_RC_4_كريبتو_API_فيريفيبو": "msoffcrypto.method.rc4_cryptoapi.DocumentRC4CryptoAPI.verifypw",
    "إم_إس_أوفيس_كريبتو_ميثود_كسور_وبفوسكاتيون_دوكومينت_XOR": "msoffcrypto.method.xor_obfuscation.DocumentXOR",
    "إم_إس_أوفيس_كريبتو_ميثود_كسور_وبفوسكاتيون_دوكومينت_XOR_إنشاء_كسور_اري_ميثود_1": "msoffcrypto.method.xor_obfuscation.DocumentXOR.create_xor_array_method1",
    "إم_إس_أوفيس_كريبتو_ميثود_كسور_وبفوسكاتيون_دوكومينت_XOR_إنشاء_كسور_مفتاح_ميثود_1": "msoffcrypto.method.xor_obfuscation.DocumentXOR.create_xor_key_method1",
    "إم_إس_أوفيس_كريبتو_ميثود_كسور_وبفوسكاتيون_دوكومينت_XOR_ديكريبت": "msoffcrypto.method.xor_obfuscation.DocumentXOR.decrypt",
    "إم_إس_أوفيس_كريبتو_ميثود_كسور_وبفوسكاتيون_دوكومينت_XOR_رور": "msoffcrypto.method.xor_obfuscation.DocumentXOR.ror",
    "إم_إس_أوفيس_كريبتو_ميثود_كسور_وبفوسكاتيون_دوكومينت_XOR_رول": "msoffcrypto.method.xor_obfuscation.DocumentXOR.rol",
    "إم_إس_أوفيس_كريبتو_ميثود_كسور_وبفوسكاتيون_دوكومينت_XOR_فيريفيبو": "msoffcrypto.method.xor_obfuscation.DocumentXOR.verifypw",
    "إم_إس_أوفيس_كريبتو_ميثود_كسور_وبفوسكاتيون_دوكومينت_XOR_كسور_رور": "msoffcrypto.method.xor_obfuscation.DocumentXOR.xor_ror",
    "إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_DS_بوس": "msoffcrypto.method.container.ecma376_encrypted.DSPos",
    "إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_ECMA_376_ينكريبتيد": "msoffcrypto.method.container.ecma376_encrypted.ECMA376Encrypted",
    "إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_ECMA_376_ينكريبتيد_اكتب_إلى": "msoffcrypto.method.container.ecma376_encrypted.ECMA376Encrypted.write_to",
    "إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_ECMA_376_ينكريبتيد_ضبط_بيلود": "msoffcrypto.method.container.ecma376_encrypted.ECMA376Encrypted.set_payload",
    "إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_ECMA_376_ينكريبتيد_لياوت": "msoffcrypto.method.container.ecma376_encrypted.ECMA376EncryptedLayout",
    "إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_ECMA_376_ينكريبتيد_لياوت_وفسيت_بيانات": "msoffcrypto.method.container.ecma376_encrypted.ECMA376EncryptedLayout.offsetData",
    "إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_ECMA_376_ينكريبتيد_لياوت_وفسيت_ديفات": "msoffcrypto.method.container.ecma376_encrypted.ECMA376EncryptedLayout.offsetDifat",
    "إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_ECMA_376_ينكريبتيد_لياوت_وفسيت_ميني_بيانات": "msoffcrypto.method.container.ecma376_encrypted.ECMA376EncryptedLayout.offsetMiniData",
    "إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_افتراضي_كونتينت": "msoffcrypto.method.container.ecma376_encrypted.DefaultContent",
    "إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_تاريخ_ووقت_2_فيليتيم": "msoffcrypto.method.container.ecma376_encrypted.datetime2filetime",
    "إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_ديريكتوري_ينتري": "msoffcrypto.method.container.ecma376_encrypted.DirectoryEntry",
    "إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_ديريكتوري_ينتري_اكتب_فيليتيم": "msoffcrypto.method.container.ecma376_encrypted.DirectoryEntry.write_filetime",
    "إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_ديريكتوري_ينتري_اكتب_هيدير_إلى": "msoffcrypto.method.container.ecma376_encrypted.DirectoryEntry.write_header_to",
    "إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_ديريكتوري_ينتري_نوع": "msoffcrypto.method.container.ecma376_encrypted.DirectoryEntryType",
    "إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_ريد_بلاك": "msoffcrypto.method.container.ecma376_encrypted.RedBlack",
    "إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_سيكتور_أنواع": "msoffcrypto.method.container.ecma376_encrypted.SectorTypes",
    "إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_هيدير": "msoffcrypto.method.container.ecma376_encrypted.Header",
    "إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_هيدير_اكتب_إلى": "msoffcrypto.method.container.ecma376_encrypted.Header.write_to",
    "إم_إس_أوفيس_كريبتو_ميثود_يكما_376_اجيل_ECMA_376_اجيل": "msoffcrypto.method.ecma376_agile.ECMA376Agile",
    "إم_إس_أوفيس_كريبتو_ميثود_يكما_376_اجيل_ECMA_376_اجيل_جلب_ينكريبتيون_ينفورماتيون": "msoffcrypto.method.ecma376_agile.ECMA376Agile.get_encryption_information",
    "إم_إس_أوفيس_كريبتو_ميثود_يكما_376_اجيل_ECMA_376_اجيل_جينيرات_ينتيجريتي_باراميتير": "msoffcrypto.method.ecma376_agile.ECMA376Agile.generate_integrity_parameter",
    "إم_إس_أوفيس_كريبتو_ميثود_يكما_376_اجيل_ECMA_376_اجيل_جينيرات_ينكريبتيون_باراميتيرس": "msoffcrypto.method.ecma376_agile.ECMA376Agile.generate_encryption_parameters",
    "إم_إس_أوفيس_كريبتو_ميثود_يكما_376_اجيل_ECMA_376_اجيل_ديكريبت": "msoffcrypto.method.ecma376_agile.ECMA376Agile.decrypt",
    "إم_إس_أوفيس_كريبتو_ميثود_يكما_376_اجيل_ECMA_376_اجيل_سيفير_بارامس": "msoffcrypto.method.ecma376_agile.ECMA376AgileCipherParams",
    "إم_إس_أوفيس_كريبتو_ميثود_يكما_376_اجيل_ECMA_376_اجيل_فيريفي_باسورد": "msoffcrypto.method.ecma376_agile.ECMA376Agile.verify_password",
    "إم_إس_أوفيس_كريبتو_ميثود_يكما_376_اجيل_ECMA_376_اجيل_فيريفي_ينتيجريتي": "msoffcrypto.method.ecma376_agile.ECMA376Agile.verify_integrity",
    "إم_إس_أوفيس_كريبتو_ميثود_يكما_376_اجيل_ECMA_376_اجيل_ماكيكي_فروم_باسورد": "msoffcrypto.method.ecma376_agile.ECMA376Agile.makekey_from_password",
    "إم_إس_أوفيس_كريبتو_ميثود_يكما_376_اجيل_ECMA_376_اجيل_ماكيكي_فروم_بريفكي": "msoffcrypto.method.ecma376_agile.ECMA376Agile.makekey_from_privkey",
    "إم_إس_أوفيس_كريبتو_ميثود_يكما_376_اجيل_ECMA_376_اجيل_ينكريبت": "msoffcrypto.method.ecma376_agile.ECMA376Agile.encrypt",
    "إم_إس_أوفيس_كريبتو_ميثود_يكما_376_اجيل_ECMA_376_اجيل_ينكريبت_بيلود": "msoffcrypto.method.ecma376_agile.ECMA376Agile.encrypt_payload",
    "إم_إس_أوفيس_كريبتو_ميثود_يكما_376_اجيل_ECMA_376_اجيل_ينكريبتيون_معلومات": "msoffcrypto.method.ecma376_agile.ECMA376AgileEncryptionInfo",
    "إم_إس_أوفيس_كريبتو_ميثود_يكما_376_اجيل_ECMA_376_اجيل_ينكريبتيون_معلومات_إلى_ينكريبتيون_ديسكريبتور": "msoffcrypto.method.ecma376_agile.ECMA376AgileEncryptionInfo.toEncryptionDescriptor",
    "إم_إس_أوفيس_كريبتو_ميثود_يكما_376_اجيل_ECMA_376_اجيل_ينكريبتيون_معلومات_جلب_ينكريبتيون_ديسكريبتور_هيدير": "msoffcrypto.method.ecma376_agile.ECMA376AgileEncryptionInfo.getEncryptionDescriptorHeader",
    "إم_إس_أوفيس_كريبتو_ميثود_يكما_376_ستاندارد_ECMA_376_ستاندارد": "msoffcrypto.method.ecma376_standard.ECMA376Standard",
    "إم_إس_أوفيس_كريبتو_ميثود_يكما_376_ستاندارد_ECMA_376_ستاندارد_ديكريبت": "msoffcrypto.method.ecma376_standard.ECMA376Standard.decrypt",
    "إم_إس_أوفيس_كريبتو_ميثود_يكما_376_ستاندارد_ECMA_376_ستاندارد_فيريفيكي": "msoffcrypto.method.ecma376_standard.ECMA376Standard.verifykey",
    "إم_إس_أوفيس_كريبتو_ميثود_يكما_376_ستاندارد_ECMA_376_ستاندارد_ماكيكي_فروم_باسورد": "msoffcrypto.method.ecma376_standard.ECMA376Standard.makekey_from_password",
    "إم_إس_أوفيس_كريبتو_ميثود_يكما_376_يكستينسيبل_ECMA_376_يكستينسيبل": "msoffcrypto.method.ecma376_extensible.ECMA376Extensible",
    "إم_إس_أوفيس_كريبتو_وفيك_ملف": "msoffcrypto.OfficeFile",
    "إم_إس_أوفيس_كريبتو_يكسيبتيونس_بارس_خطأ": "msoffcrypto.exceptions.ParseError",
    "إم_إس_أوفيس_كريبتو_يكسيبتيونس_ديكريبتيون_خطأ": "msoffcrypto.exceptions.DecryptionError",
    "إم_إس_أوفيس_كريبتو_يكسيبتيونس_ملف_فورمات_خطأ": "msoffcrypto.exceptions.FileFormatError",
    "إم_إس_أوفيس_كريبتو_يكسيبتيونس_ينفاليد_مفتاح_خطأ": "msoffcrypto.exceptions.InvalidKeyError",
    "إم_إس_أوفيس_كريبتو_يكسيبتيونس_ينكريبتيون_خطأ": "msoffcrypto.exceptions.EncryptionError",
}

MSOFFCRYPTO_CONSTS = {
    "إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_ديريكتوري_ينتري_نوع_EMPTY": "msoffcrypto.method.container.ecma376_encrypted.DirectoryEntryType.EMPTY",
    "إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_ديريكتوري_ينتري_نوع_LOCK_BYTES": "msoffcrypto.method.container.ecma376_encrypted.DirectoryEntryType.LOCK_BYTES",
    "إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_ديريكتوري_ينتري_نوع_ROOT_ستوراج": "msoffcrypto.method.container.ecma376_encrypted.DirectoryEntryType.ROOT_STORAGE",
    "إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_ديريكتوري_ينتري_نوع_بروبيرتي": "msoffcrypto.method.container.ecma376_encrypted.DirectoryEntryType.PROPERTY",
    "إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_ديريكتوري_ينتري_نوع_تدفق": "msoffcrypto.method.container.ecma376_encrypted.DirectoryEntryType.STREAM",
    "إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_ديريكتوري_ينتري_نوع_ستوراج": "msoffcrypto.method.container.ecma376_encrypted.DirectoryEntryType.STORAGE",
    "إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_ريد_بلاك_BLACK": "msoffcrypto.method.container.ecma376_encrypted.RedBlack.BLACK",
    "إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_ريد_بلاك_RED": "msoffcrypto.method.container.ecma376_encrypted.RedBlack.RED",
    "إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_سيكتور_أنواع_ديفسيكت": "msoffcrypto.method.container.ecma376_encrypted.SectorTypes.DIFSECT",
    "إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_سيكتور_أنواع_فاتسيكت": "msoffcrypto.method.container.ecma376_encrypted.SectorTypes.FATSECT",
    "إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_سيكتور_أنواع_فريسيكت": "msoffcrypto.method.container.ecma376_encrypted.SectorTypes.FREESECT",
    "إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_سيكتور_أنواع_ماكسريجسيكت": "msoffcrypto.method.container.ecma376_encrypted.SectorTypes.MAXREGSECT",
    "إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_سيكتور_أنواع_نوستريم": "msoffcrypto.method.container.ecma376_encrypted.SectorTypes.NOSTREAM",
    "إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_سيكتور_أنواع_يندوفتشين": "msoffcrypto.method.container.ecma376_encrypted.SectorTypes.ENDOFCHAIN",
    "إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_هيدير_بوفير_SIZE": "msoffcrypto.method.container.ecma376_encrypted.Header.BUFFER_SIZE",
    "إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_هيدير_فيرستنومديفات": "msoffcrypto.method.container.ecma376_encrypted.Header.FIRSTNUMDIFAT",
}

IMPORT_MODULES = ['msoffcrypto', 'msoffcrypto.exceptions', 'msoffcrypto.format.base', 'msoffcrypto.format.doc97', 'msoffcrypto.format.ooxml', 'msoffcrypto.format.ppt97', 'msoffcrypto.format.xls97', 'msoffcrypto.method.container.ecma376_encrypted', 'msoffcrypto.method.ecma376_agile', 'msoffcrypto.method.ecma376_extensible', 'msoffcrypto.method.ecma376_standard', 'msoffcrypto.method.rc4', 'msoffcrypto.method.rc4_cryptoapi', 'msoffcrypto.method.xor_obfuscation']
IMPORT_CHECK = r"(?<![\w.])(?:msoffcrypto)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MSOFFCRYPTO_HELP = [
    "# msoffcrypto - فك تشفير أوفيس",
]

_MSOFFCRYPTO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _msoffcrypto_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MSOFFCRYPTO_CONSTS:
        return MSOFFCRYPTO_CONSTS[word]
    if word in MSOFFCRYPTO_FUNCS:
        return MSOFFCRYPTO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MSOFFCRYPTO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MSOFFCRYPTO_TOKEN.sub(_msoffcrypto_replace, text)
