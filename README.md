Last updated: 2026-12-08

# مكتبة llvm2py للغة APL

مكتبة llvm2py للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `llvm2py`.

## التثبيت

```
عمار مكتبة تحميل llvm2py
```

أو من داخل مشروعك:

```apl
استورد llvm2py
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `llvm2py`، فلازم تكون متسطبة:

```
pip install llvm2py
```

## الكلمات اللي بتضيفها

**71 عنصراً عربياً** (الدوال: 71، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `لفم_2_بي_ير_بلوك_بلوك` | `llvm2py.ir.block.Block` | دالة |
| `لفم_2_بي_ير_بلوك_بلوك_يملك_نو_كالس` | `llvm2py.ir.block.Block.has_no_calls` | دالة |
| `لفم_2_بي_ير_جلوبال_فاريابل_جلوبال_فاريابل` | `llvm2py.ir.global_variable.GlobalVariable` | دالة |
| `لفم_2_بي_ير_جلوبال_وبجيكت_جلوبال_وبجيكت` | `llvm2py.ir.global_object.GlobalObject` | دالة |
| `لفم_2_بي_ير_سوبورت_اترس_إلى_قاموس` | `llvm2py.ir.support.attrs_to_dict` | دالة |
| `لفم_2_بي_ير_سوبورت_اترس_قائمة_إلى_قاموس` | `llvm2py.ir.support.attrs_list_to_dict` | دالة |
| `لفم_2_بي_ير_سوبورت_ارجومينت_اتريبوتيس` | `llvm2py.ir.support.argument_attributes` | دالة |
| `لفم_2_بي_ير_سوبورت_ارجومينتس_اتريبوتيس` | `llvm2py.ir.support.arguments_attributes` | دالة |
| `لفم_2_بي_ير_سوبورت_ريت_اتريبوتيس` | `llvm2py.ir.support.ret_attributes` | دالة |
| `لفم_2_بي_ير_سوبورت_فونكتيون_اتريبوتيس` | `llvm2py.ir.support.function_attributes` | دالة |
| `لفم_2_بي_ير_فونكتيون_فونكتيون` | `llvm2py.ir.function.Function` | دالة |
| `لفم_2_بي_ير_فونكتيون_فونكتيون_يملك_نو_بودي` | `llvm2py.ir.function.Function.has_no_body` | دالة |
| `لفم_2_بي_ير_قيمة_قيمة` | `llvm2py.ir.value.Value` | دالة |
| `لفم_2_بي_ير_قيمة_ينستروكتيون` | `llvm2py.ir.value.Instruction` | دالة |
| `لفم_2_بي_ير_مودول_مودول` | `llvm2py.ir.module.Module` | دالة |
| `لفم_2_بي_ير_نوع_FP_نوع` | `llvm2py.ir.type.FPType` | دالة |
| `لفم_2_بي_ير_نوع_X86_امكس_نوع` | `llvm2py.ir.type.X86_amxType` | دالة |
| `لفم_2_بي_ير_نوع_اري_نوع` | `llvm2py.ir.type.ArrayType` | دالة |
| `لفم_2_بي_ير_نوع_بتر_نوع` | `llvm2py.ir.type.PtrType` | دالة |
| `لفم_2_بي_ير_نوع_تارجيت_يكستينسيون_نوع` | `llvm2py.ir.type.TargetExtensionType` | دالة |
| `لفم_2_بي_ير_نوع_توكين_نوع` | `llvm2py.ir.type.TokenType` | دالة |
| `لفم_2_بي_ير_نوع_ستروكتور_نوع` | `llvm2py.ir.type.StructureType` | دالة |
| `لفم_2_بي_ير_نوع_فونكتيون_نوع` | `llvm2py.ir.type.FunctionType` | دالة |
| `لفم_2_بي_ير_نوع_فويد_نوع` | `llvm2py.ir.type.VoidType` | دالة |
| `لفم_2_بي_ير_نوع_فيكتور_نوع` | `llvm2py.ir.type.VectorType` | دالة |
| `لفم_2_بي_ير_نوع_لابيل_نوع` | `llvm2py.ir.type.LabelType` | دالة |
| `لفم_2_بي_ير_نوع_ميتاداتا_نوع` | `llvm2py.ir.type.MetadataType` | دالة |
| `لفم_2_بي_ير_نوع_وباكوي_نوع` | `llvm2py.ir.type.OpaqueType` | دالة |
| `لفم_2_بي_ير_نوع_ينتيجير_نوع` | `llvm2py.ir.type.IntegerType` | دالة |
| `لفم_2_بي_ير_ينستروكتيون_F_كمب` | `llvm2py.ir.instruction.FCmp` | دالة |
| `لفم_2_بي_ير_ينستروكتيون_I_كمب` | `llvm2py.ir.instruction.ICmp` | دالة |
| `لفم_2_بي_ير_ينستروكتيون_أدرج_قيمة` | `llvm2py.ir.instruction.InsertValue` | دالة |
| `لفم_2_بي_ير_ينستروكتيون_أدرج_يليمينت` | `llvm2py.ir.instruction.InsertElement` | دالة |
| `لفم_2_بي_ير_ينستروكتيون_اتوميك_رمو` | `llvm2py.ir.instruction.AtomicRmw` | دالة |
| `لفم_2_بي_ير_ينستروكتيون_استدعاء` | `llvm2py.ir.instruction.Call` | دالة |
| `لفم_2_بي_ير_ينستروكتيون_استدعاء_بر` | `llvm2py.ir.instruction.CallBr` | دالة |
| `لفم_2_بي_ير_ينستروكتيون_الوكا` | `llvm2py.ir.instruction.Alloca` | دالة |
| `لفم_2_بي_ير_ينستروكتيون_بر` | `llvm2py.ir.instruction.Br` | دالة |
| `لفم_2_بي_ير_ينستروكتيون_بين_وب` | `llvm2py.ir.instruction.BinOp` | دالة |
| `لفم_2_بي_ير_ينستروكتيون_جلب_يليمينت_بتر` | `llvm2py.ir.instruction.GetElementPtr` | دالة |
| `لفم_2_بي_ير_ينستروكتيون_حمّل` | `llvm2py.ir.instruction.Load` | دالة |
| `لفم_2_بي_ير_ينستروكتيون_ريت` | `llvm2py.ir.instruction.Ret` | دالة |
| `لفم_2_بي_ير_ينستروكتيون_ريسوم` | `llvm2py.ir.instruction.Resume` | دالة |
| `لفم_2_بي_ير_ينستروكتيون_ستور` | `llvm2py.ir.instruction.Store` | دالة |
| `لفم_2_بي_ير_ينستروكتيون_سويتش` | `llvm2py.ir.instruction.Switch` | دالة |
| `لفم_2_بي_ير_ينستروكتيون_سيليكت` | `llvm2py.ir.instruction.Select` | دالة |
| `لفم_2_بي_ير_ينستروكتيون_شوفل_فيكتور` | `llvm2py.ir.instruction.ShuffleVector` | دالة |
| `لفم_2_بي_ير_ينستروكتيون_فا_ارج` | `llvm2py.ir.instruction.VaArg` | دالة |
| `لفم_2_بي_ير_ينستروكتيون_فريز` | `llvm2py.ir.instruction.Freeze` | دالة |
| `لفم_2_بي_ير_ينستروكتيون_في` | `llvm2py.ir.instruction.Phi` | دالة |
| `لفم_2_بي_ير_ينستروكتيون_فينك` | `llvm2py.ir.instruction.Fence` | دالة |
| `لفم_2_بي_ير_ينستروكتيون_كاتش_حشو` | `llvm2py.ir.instruction.CatchPad` | دالة |
| `لفم_2_بي_ير_ينستروكتيون_كاتش_ريت` | `llvm2py.ir.instruction.CatchRet` | دالة |
| `لفم_2_بي_ير_ينستروكتيون_كاتش_سويتش` | `llvm2py.ir.instruction.CatchSwitch` | دالة |
| `لفم_2_بي_ير_ينستروكتيون_كلينوب_حشو` | `llvm2py.ir.instruction.CleanupPad` | دالة |
| `لفم_2_بي_ير_ينستروكتيون_كلينوب_ريت` | `llvm2py.ir.instruction.CleanupRet` | دالة |
| `لفم_2_بي_ير_ينستروكتيون_كمب_كستشج` | `llvm2py.ir.instruction.CmpXchg` | دالة |
| `لفم_2_بي_ير_ينستروكتيون_كونفيرسيون` | `llvm2py.ir.instruction.Conversion` | دالة |
| `لفم_2_بي_ير_ينستروكتيون_لاندينج_حشو` | `llvm2py.ir.instruction.LandingPad` | دالة |
| `لفم_2_بي_ير_ينستروكتيون_وناري_وب` | `llvm2py.ir.instruction.UnaryOp` | دالة |
| `لفم_2_بي_ير_ينستروكتيون_ونريتشيبل` | `llvm2py.ir.instruction.Unreacheble` | دالة |
| `لفم_2_بي_ير_ينستروكتيون_يكستراكت_قيمة` | `llvm2py.ir.instruction.ExtractValue` | دالة |
| `لفم_2_بي_ير_ينستروكتيون_يكستراكت_يليمينت` | `llvm2py.ir.instruction.ExtractElement` | دالة |
| `لفم_2_بي_ير_ينستروكتيون_ينديريكت_بر` | `llvm2py.ir.instruction.IndirectBr` | دالة |
| `لفم_2_بي_ير_ينستروكتيون_ينفوك` | `llvm2py.ir.instruction.Invoke` | دالة |
| `لفم_2_بي_ير_ينوم_ثريد_لوكال` | `llvm2py.ir.enum.ThreadLocal` | دالة |
| `لفم_2_بي_ير_ينوم_فيسيبيليتي_أنواع` | `llvm2py.ir.enum.VisibilityTypes` | دالة |
| `لفم_2_بي_ير_ينوم_كالينج_كونف` | `llvm2py.ir.enum.CallingConv` | دالة |
| `لفم_2_بي_ير_ينوم_لينكاج_نوع` | `llvm2py.ir.enum.LinkageType` | دالة |
| `لفم_2_بي_ير_ينوم_ورديرينج` | `llvm2py.ir.enum.Ordering` | دالة |
| `لفم_2_بي_ير_ينوم_وناميد_ادر` | `llvm2py.ir.enum.UnnamedAddr` | دالة |
