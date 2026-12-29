Last updated: 2026-12-02

# مكتبة msoffcrypto للغة APL

فك تشفير أوفيس. كلمات عربية للغة APL تلف حزمة Python الحقيقية `msoffcrypto`.

## التثبيت

```
عمار مكتبة تحميل msoffcrypto
```

أو من داخل مشروعك:

```apl
استورد msoffcrypto
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `msoffcrypto`، فلازم تكون متسطبة:

```
pip install msoffcrypto-tool
```

## الكلمات اللي بتضيفها

**103 عنصراً عربياً** (الدوال: 87، الثوابت: 16).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `إم_إس_أوفيس_كريبتو_فورمات_أساس_أساس_وفيك_ملف` | `msoffcrypto.format.base.BaseOfficeFile` | دالة |
| `إم_إس_أوفيس_كريبتو_فورمات_أساس_أساس_وفيك_ملف_حمّل_مفتاح` | `msoffcrypto.format.base.BaseOfficeFile.load_key` | دالة |
| `إم_إس_أوفيس_كريبتو_فورمات_أساس_أساس_وفيك_ملف_ديكريبت` | `msoffcrypto.format.base.BaseOfficeFile.decrypt` | دالة |
| `إم_إس_أوفيس_كريبتو_فورمات_أساس_أساس_وفيك_ملف_يس_ينكريبتيد` | `msoffcrypto.format.base.BaseOfficeFile.is_encrypted` | دالة |
| `إم_إس_أوفيس_كريبتو_فورمات_بت_97_بت_97_ملف` | `msoffcrypto.format.ppt97.Ppt97File` | دالة |
| `إم_إس_أوفيس_كريبتو_فورمات_بت_97_بت_97_ملف_حمّل_مفتاح` | `msoffcrypto.format.ppt97.Ppt97File.load_key` | دالة |
| `إم_إس_أوفيس_كريبتو_فورمات_بت_97_بت_97_ملف_ديكريبت` | `msoffcrypto.format.ppt97.Ppt97File.decrypt` | دالة |
| `إم_إس_أوفيس_كريبتو_فورمات_بت_97_بت_97_ملف_يس_ينكريبتيد` | `msoffcrypto.format.ppt97.Ppt97File.is_encrypted` | دالة |
| `إم_إس_أوفيس_كريبتو_فورمات_بت_97_بيرسيست_ديريكتوري_اتوم` | `msoffcrypto.format.ppt97.PersistDirectoryAtom` | دالة |
| `إم_إس_أوفيس_كريبتو_فورمات_بت_97_بيرسيست_ديريكتوري_ينتري` | `msoffcrypto.format.ppt97.PersistDirectoryEntry` | دالة |
| `إم_إس_أوفيس_كريبتو_فورمات_بت_97_ريكورد_هيدير` | `msoffcrypto.format.ppt97.RecordHeader` | دالة |
| `إم_إس_أوفيس_كريبتو_فورمات_بت_97_كورينت_وسير` | `msoffcrypto.format.ppt97.CurrentUser` | دالة |
| `إم_إس_أوفيس_كريبتو_فورمات_بت_97_كورينت_وسير_اتوم` | `msoffcrypto.format.ppt97.CurrentUserAtom` | دالة |
| `إم_إس_أوفيس_كريبتو_فورمات_بت_97_كونستروكت_بيرسيستوبجيكتديريكتوري` | `msoffcrypto.format.ppt97.construct_persistobjectdirectory` | دالة |
| `إم_إس_أوفيس_كريبتو_فورمات_بت_97_وسير_يديت_اتوم` | `msoffcrypto.format.ppt97.UserEditAtom` | دالة |
| `إم_إس_أوفيس_كريبتو_فورمات_دوك_97_دوك_97_ملف` | `msoffcrypto.format.doc97.Doc97File` | دالة |
| `إم_إس_أوفيس_كريبتو_فورمات_دوك_97_دوك_97_ملف_حمّل_مفتاح` | `msoffcrypto.format.doc97.Doc97File.load_key` | دالة |
| `إم_إس_أوفيس_كريبتو_فورمات_دوك_97_دوك_97_ملف_ديكريبت` | `msoffcrypto.format.doc97.Doc97File.decrypt` | دالة |
| `إم_إس_أوفيس_كريبتو_فورمات_دوك_97_دوك_97_ملف_يس_ينكريبتيد` | `msoffcrypto.format.doc97.Doc97File.is_encrypted` | دالة |
| `إم_إس_أوفيس_كريبتو_فورمات_دوك_97_فيب_أساس` | `msoffcrypto.format.doc97.FibBase` | دالة |
| `إم_إس_أوفيس_كريبتو_فورمات_كسلس_97_كسلس_97_ملف` | `msoffcrypto.format.xls97.Xls97File` | دالة |
| `إم_إس_أوفيس_كريبتو_فورمات_كسلس_97_كسلس_97_ملف_حمّل_مفتاح` | `msoffcrypto.format.xls97.Xls97File.load_key` | دالة |
| `إم_إس_أوفيس_كريبتو_فورمات_كسلس_97_كسلس_97_ملف_ديكريبت` | `msoffcrypto.format.xls97.Xls97File.decrypt` | دالة |
| `إم_إس_أوفيس_كريبتو_فورمات_كسلس_97_كسلس_97_ملف_يس_ينكريبتيد` | `msoffcrypto.format.xls97.Xls97File.is_encrypted` | دالة |
| `إم_إس_أوفيس_كريبتو_فورمات_وكسمل_OOXML_ملف` | `msoffcrypto.format.ooxml.OOXMLFile` | دالة |
| `إم_إس_أوفيس_كريبتو_فورمات_وكسمل_OOXML_ملف_حمّل_مفتاح` | `msoffcrypto.format.ooxml.OOXMLFile.load_key` | دالة |
| `إم_إس_أوفيس_كريبتو_فورمات_وكسمل_OOXML_ملف_ديكريبت` | `msoffcrypto.format.ooxml.OOXMLFile.decrypt` | دالة |
| `إم_إس_أوفيس_كريبتو_فورمات_وكسمل_OOXML_ملف_يس_ينكريبتيد` | `msoffcrypto.format.ooxml.OOXMLFile.is_encrypted` | دالة |
| `إم_إس_أوفيس_كريبتو_فورمات_وكسمل_OOXML_ملف_ينكريبت` | `msoffcrypto.format.ooxml.OOXMLFile.encrypt` | دالة |
| `إم_إس_أوفيس_كريبتو_ميثود_رك_4_دوكومينت_RC_4` | `msoffcrypto.method.rc4.DocumentRC4` | دالة |
| `إم_إس_أوفيس_كريبتو_ميثود_رك_4_دوكومينت_RC_4_ديكريبت` | `msoffcrypto.method.rc4.DocumentRC4.decrypt` | دالة |
| `إم_إس_أوفيس_كريبتو_ميثود_رك_4_دوكومينت_RC_4_فيريفيبو` | `msoffcrypto.method.rc4.DocumentRC4.verifypw` | دالة |
| `إم_إس_أوفيس_كريبتو_ميثود_رك_4_كريبتوبي_دوكومينت_RC_4_كريبتو_API` | `msoffcrypto.method.rc4_cryptoapi.DocumentRC4CryptoAPI` | دالة |
| `إم_إس_أوفيس_كريبتو_ميثود_رك_4_كريبتوبي_دوكومينت_RC_4_كريبتو_API_ديكريبت` | `msoffcrypto.method.rc4_cryptoapi.DocumentRC4CryptoAPI.decrypt` | دالة |
| `إم_إس_أوفيس_كريبتو_ميثود_رك_4_كريبتوبي_دوكومينت_RC_4_كريبتو_API_فيريفيبو` | `msoffcrypto.method.rc4_cryptoapi.DocumentRC4CryptoAPI.verifypw` | دالة |
| `إم_إس_أوفيس_كريبتو_ميثود_كسور_وبفوسكاتيون_دوكومينت_XOR` | `msoffcrypto.method.xor_obfuscation.DocumentXOR` | دالة |
| `إم_إس_أوفيس_كريبتو_ميثود_كسور_وبفوسكاتيون_دوكومينت_XOR_إنشاء_كسور_اري_ميثود_1` | `msoffcrypto.method.xor_obfuscation.DocumentXOR.create_xor_array_method1` | دالة |
| `إم_إس_أوفيس_كريبتو_ميثود_كسور_وبفوسكاتيون_دوكومينت_XOR_إنشاء_كسور_مفتاح_ميثود_1` | `msoffcrypto.method.xor_obfuscation.DocumentXOR.create_xor_key_method1` | دالة |
| `إم_إس_أوفيس_كريبتو_ميثود_كسور_وبفوسكاتيون_دوكومينت_XOR_ديكريبت` | `msoffcrypto.method.xor_obfuscation.DocumentXOR.decrypt` | دالة |
| `إم_إس_أوفيس_كريبتو_ميثود_كسور_وبفوسكاتيون_دوكومينت_XOR_رور` | `msoffcrypto.method.xor_obfuscation.DocumentXOR.ror` | دالة |
| `إم_إس_أوفيس_كريبتو_ميثود_كسور_وبفوسكاتيون_دوكومينت_XOR_رول` | `msoffcrypto.method.xor_obfuscation.DocumentXOR.rol` | دالة |
| `إم_إس_أوفيس_كريبتو_ميثود_كسور_وبفوسكاتيون_دوكومينت_XOR_فيريفيبو` | `msoffcrypto.method.xor_obfuscation.DocumentXOR.verifypw` | دالة |
| `إم_إس_أوفيس_كريبتو_ميثود_كسور_وبفوسكاتيون_دوكومينت_XOR_كسور_رور` | `msoffcrypto.method.xor_obfuscation.DocumentXOR.xor_ror` | دالة |
| `إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_DS_بوس` | `msoffcrypto.method.container.ecma376_encrypted.DSPos` | دالة |
| `إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_ECMA_376_ينكريبتيد` | `msoffcrypto.method.container.ecma376_encrypted.ECMA376Encrypted` | دالة |
| `إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_ECMA_376_ينكريبتيد_اكتب_إلى` | `msoffcrypto.method.container.ecma376_encrypted.ECMA376Encrypted.write_to` | دالة |
| `إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_ECMA_376_ينكريبتيد_ضبط_بيلود` | `msoffcrypto.method.container.ecma376_encrypted.ECMA376Encrypted.set_payload` | دالة |
| `إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_ECMA_376_ينكريبتيد_لياوت` | `msoffcrypto.method.container.ecma376_encrypted.ECMA376EncryptedLayout` | دالة |
| `إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_ECMA_376_ينكريبتيد_لياوت_وفسيت_بيانات` | `msoffcrypto.method.container.ecma376_encrypted.ECMA376EncryptedLayout.offsetData` | دالة |
| `إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_ECMA_376_ينكريبتيد_لياوت_وفسيت_ديفات` | `msoffcrypto.method.container.ecma376_encrypted.ECMA376EncryptedLayout.offsetDifat` | دالة |
| `إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_ECMA_376_ينكريبتيد_لياوت_وفسيت_ميني_بيانات` | `msoffcrypto.method.container.ecma376_encrypted.ECMA376EncryptedLayout.offsetMiniData` | دالة |
| `إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_افتراضي_كونتينت` | `msoffcrypto.method.container.ecma376_encrypted.DefaultContent` | دالة |
| `إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_تاريخ_ووقت_2_فيليتيم` | `msoffcrypto.method.container.ecma376_encrypted.datetime2filetime` | دالة |
| `إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_ديريكتوري_ينتري` | `msoffcrypto.method.container.ecma376_encrypted.DirectoryEntry` | دالة |
| `إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_ديريكتوري_ينتري_اكتب_فيليتيم` | `msoffcrypto.method.container.ecma376_encrypted.DirectoryEntry.write_filetime` | دالة |
| `إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_ديريكتوري_ينتري_اكتب_هيدير_إلى` | `msoffcrypto.method.container.ecma376_encrypted.DirectoryEntry.write_header_to` | دالة |
| `إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_ديريكتوري_ينتري_نوع` | `msoffcrypto.method.container.ecma376_encrypted.DirectoryEntryType` | دالة |
| `إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_ريد_بلاك` | `msoffcrypto.method.container.ecma376_encrypted.RedBlack` | دالة |
| `إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_سيكتور_أنواع` | `msoffcrypto.method.container.ecma376_encrypted.SectorTypes` | دالة |
| `إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_هيدير` | `msoffcrypto.method.container.ecma376_encrypted.Header` | دالة |
| `إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_هيدير_اكتب_إلى` | `msoffcrypto.method.container.ecma376_encrypted.Header.write_to` | دالة |
| `إم_إس_أوفيس_كريبتو_ميثود_يكما_376_اجيل_ECMA_376_اجيل` | `msoffcrypto.method.ecma376_agile.ECMA376Agile` | دالة |
| `إم_إس_أوفيس_كريبتو_ميثود_يكما_376_اجيل_ECMA_376_اجيل_جلب_ينكريبتيون_ينفورماتيون` | `msoffcrypto.method.ecma376_agile.ECMA376Agile.get_encryption_information` | دالة |
| `إم_إس_أوفيس_كريبتو_ميثود_يكما_376_اجيل_ECMA_376_اجيل_جينيرات_ينتيجريتي_باراميتير` | `msoffcrypto.method.ecma376_agile.ECMA376Agile.generate_integrity_parameter` | دالة |
| `إم_إس_أوفيس_كريبتو_ميثود_يكما_376_اجيل_ECMA_376_اجيل_جينيرات_ينكريبتيون_باراميتيرس` | `msoffcrypto.method.ecma376_agile.ECMA376Agile.generate_encryption_parameters` | دالة |
| `إم_إس_أوفيس_كريبتو_ميثود_يكما_376_اجيل_ECMA_376_اجيل_ديكريبت` | `msoffcrypto.method.ecma376_agile.ECMA376Agile.decrypt` | دالة |
| `إم_إس_أوفيس_كريبتو_ميثود_يكما_376_اجيل_ECMA_376_اجيل_سيفير_بارامس` | `msoffcrypto.method.ecma376_agile.ECMA376AgileCipherParams` | دالة |
| `إم_إس_أوفيس_كريبتو_ميثود_يكما_376_اجيل_ECMA_376_اجيل_فيريفي_باسورد` | `msoffcrypto.method.ecma376_agile.ECMA376Agile.verify_password` | دالة |
| `إم_إس_أوفيس_كريبتو_ميثود_يكما_376_اجيل_ECMA_376_اجيل_فيريفي_ينتيجريتي` | `msoffcrypto.method.ecma376_agile.ECMA376Agile.verify_integrity` | دالة |
| `إم_إس_أوفيس_كريبتو_ميثود_يكما_376_اجيل_ECMA_376_اجيل_ماكيكي_فروم_باسورد` | `msoffcrypto.method.ecma376_agile.ECMA376Agile.makekey_from_password` | دالة |
| `إم_إس_أوفيس_كريبتو_ميثود_يكما_376_اجيل_ECMA_376_اجيل_ماكيكي_فروم_بريفكي` | `msoffcrypto.method.ecma376_agile.ECMA376Agile.makekey_from_privkey` | دالة |
| `إم_إس_أوفيس_كريبتو_ميثود_يكما_376_اجيل_ECMA_376_اجيل_ينكريبت` | `msoffcrypto.method.ecma376_agile.ECMA376Agile.encrypt` | دالة |
| `إم_إس_أوفيس_كريبتو_ميثود_يكما_376_اجيل_ECMA_376_اجيل_ينكريبت_بيلود` | `msoffcrypto.method.ecma376_agile.ECMA376Agile.encrypt_payload` | دالة |
| `إم_إس_أوفيس_كريبتو_ميثود_يكما_376_اجيل_ECMA_376_اجيل_ينكريبتيون_معلومات` | `msoffcrypto.method.ecma376_agile.ECMA376AgileEncryptionInfo` | دالة |
| `إم_إس_أوفيس_كريبتو_ميثود_يكما_376_اجيل_ECMA_376_اجيل_ينكريبتيون_معلومات_إلى_ينكريبتيون_ديسكريبتور` | `msoffcrypto.method.ecma376_agile.ECMA376AgileEncryptionInfo.toEncryptionDescriptor` | دالة |
| `إم_إس_أوفيس_كريبتو_ميثود_يكما_376_اجيل_ECMA_376_اجيل_ينكريبتيون_معلومات_جلب_ينكريبتيون_ديسكريبتور_هيدير` | `msoffcrypto.method.ecma376_agile.ECMA376AgileEncryptionInfo.getEncryptionDescriptorHeader` | دالة |
| `إم_إس_أوفيس_كريبتو_ميثود_يكما_376_ستاندارد_ECMA_376_ستاندارد` | `msoffcrypto.method.ecma376_standard.ECMA376Standard` | دالة |
| `إم_إس_أوفيس_كريبتو_ميثود_يكما_376_ستاندارد_ECMA_376_ستاندارد_ديكريبت` | `msoffcrypto.method.ecma376_standard.ECMA376Standard.decrypt` | دالة |
| `إم_إس_أوفيس_كريبتو_ميثود_يكما_376_ستاندارد_ECMA_376_ستاندارد_فيريفيكي` | `msoffcrypto.method.ecma376_standard.ECMA376Standard.verifykey` | دالة |
| `إم_إس_أوفيس_كريبتو_ميثود_يكما_376_ستاندارد_ECMA_376_ستاندارد_ماكيكي_فروم_باسورد` | `msoffcrypto.method.ecma376_standard.ECMA376Standard.makekey_from_password` | دالة |
| `إم_إس_أوفيس_كريبتو_ميثود_يكما_376_يكستينسيبل_ECMA_376_يكستينسيبل` | `msoffcrypto.method.ecma376_extensible.ECMA376Extensible` | دالة |
| `إم_إس_أوفيس_كريبتو_وفيك_ملف` | `msoffcrypto.OfficeFile` | دالة |
| `إم_إس_أوفيس_كريبتو_يكسيبتيونس_بارس_خطأ` | `msoffcrypto.exceptions.ParseError` | دالة |
| `إم_إس_أوفيس_كريبتو_يكسيبتيونس_ديكريبتيون_خطأ` | `msoffcrypto.exceptions.DecryptionError` | دالة |
| `إم_إس_أوفيس_كريبتو_يكسيبتيونس_ملف_فورمات_خطأ` | `msoffcrypto.exceptions.FileFormatError` | دالة |
| `إم_إس_أوفيس_كريبتو_يكسيبتيونس_ينفاليد_مفتاح_خطأ` | `msoffcrypto.exceptions.InvalidKeyError` | دالة |
| `إم_إس_أوفيس_كريبتو_يكسيبتيونس_ينكريبتيون_خطأ` | `msoffcrypto.exceptions.EncryptionError` | دالة |
| `إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_ديريكتوري_ينتري_نوع_EMPTY` | `msoffcrypto.method.container.ecma376_encrypted.DirectoryEntryType.EMPTY` | ثابت |
| `إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_ديريكتوري_ينتري_نوع_LOCK_BYTES` | `msoffcrypto.method.container.ecma376_encrypted.DirectoryEntryType.LOCK_BYTES` | ثابت |
| `إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_ديريكتوري_ينتري_نوع_ROOT_ستوراج` | `msoffcrypto.method.container.ecma376_encrypted.DirectoryEntryType.ROOT_STORAGE` | ثابت |
| `إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_ديريكتوري_ينتري_نوع_بروبيرتي` | `msoffcrypto.method.container.ecma376_encrypted.DirectoryEntryType.PROPERTY` | ثابت |
| `إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_ديريكتوري_ينتري_نوع_تدفق` | `msoffcrypto.method.container.ecma376_encrypted.DirectoryEntryType.STREAM` | ثابت |
| `إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_ديريكتوري_ينتري_نوع_ستوراج` | `msoffcrypto.method.container.ecma376_encrypted.DirectoryEntryType.STORAGE` | ثابت |
| `إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_ريد_بلاك_BLACK` | `msoffcrypto.method.container.ecma376_encrypted.RedBlack.BLACK` | ثابت |
| `إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_ريد_بلاك_RED` | `msoffcrypto.method.container.ecma376_encrypted.RedBlack.RED` | ثابت |
| `إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_سيكتور_أنواع_ديفسيكت` | `msoffcrypto.method.container.ecma376_encrypted.SectorTypes.DIFSECT` | ثابت |
| `إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_سيكتور_أنواع_فاتسيكت` | `msoffcrypto.method.container.ecma376_encrypted.SectorTypes.FATSECT` | ثابت |
| `إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_سيكتور_أنواع_فريسيكت` | `msoffcrypto.method.container.ecma376_encrypted.SectorTypes.FREESECT` | ثابت |
| `إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_سيكتور_أنواع_ماكسريجسيكت` | `msoffcrypto.method.container.ecma376_encrypted.SectorTypes.MAXREGSECT` | ثابت |
| `إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_سيكتور_أنواع_نوستريم` | `msoffcrypto.method.container.ecma376_encrypted.SectorTypes.NOSTREAM` | ثابت |
| `إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_سيكتور_أنواع_يندوفتشين` | `msoffcrypto.method.container.ecma376_encrypted.SectorTypes.ENDOFCHAIN` | ثابت |
| `إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_هيدير_بوفير_SIZE` | `msoffcrypto.method.container.ecma376_encrypted.Header.BUFFER_SIZE` | ثابت |
| `إم_إس_أوفيس_كريبتو_ميثود_كونتينير_يكما_376_ينكريبتيد_هيدير_فيرستنومديفات` | `msoffcrypto.method.container.ecma376_encrypted.Header.FIRSTNUMDIFAT` | ثابت |
