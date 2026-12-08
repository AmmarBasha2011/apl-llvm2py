"""مولّد تلقائياً — مكتبة llvm2py لـ APL.

مكتبة llvm2py للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية llvm2py، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LLVM2PY_FUNCS = {
    "لفم_2_بي_ير_بلوك_بلوك": "llvm2py.ir.block.Block",
    "لفم_2_بي_ير_بلوك_بلوك_يملك_نو_كالس": "llvm2py.ir.block.Block.has_no_calls",
    "لفم_2_بي_ير_جلوبال_فاريابل_جلوبال_فاريابل": "llvm2py.ir.global_variable.GlobalVariable",
    "لفم_2_بي_ير_جلوبال_وبجيكت_جلوبال_وبجيكت": "llvm2py.ir.global_object.GlobalObject",
    "لفم_2_بي_ير_سوبورت_اترس_إلى_قاموس": "llvm2py.ir.support.attrs_to_dict",
    "لفم_2_بي_ير_سوبورت_اترس_قائمة_إلى_قاموس": "llvm2py.ir.support.attrs_list_to_dict",
    "لفم_2_بي_ير_سوبورت_ارجومينت_اتريبوتيس": "llvm2py.ir.support.argument_attributes",
    "لفم_2_بي_ير_سوبورت_ارجومينتس_اتريبوتيس": "llvm2py.ir.support.arguments_attributes",
    "لفم_2_بي_ير_سوبورت_ريت_اتريبوتيس": "llvm2py.ir.support.ret_attributes",
    "لفم_2_بي_ير_سوبورت_فونكتيون_اتريبوتيس": "llvm2py.ir.support.function_attributes",
    "لفم_2_بي_ير_فونكتيون_فونكتيون": "llvm2py.ir.function.Function",
    "لفم_2_بي_ير_فونكتيون_فونكتيون_يملك_نو_بودي": "llvm2py.ir.function.Function.has_no_body",
    "لفم_2_بي_ير_قيمة_قيمة": "llvm2py.ir.value.Value",
    "لفم_2_بي_ير_قيمة_ينستروكتيون": "llvm2py.ir.value.Instruction",
    "لفم_2_بي_ير_مودول_مودول": "llvm2py.ir.module.Module",
    "لفم_2_بي_ير_نوع_FP_نوع": "llvm2py.ir.type.FPType",
    "لفم_2_بي_ير_نوع_X86_امكس_نوع": "llvm2py.ir.type.X86_amxType",
    "لفم_2_بي_ير_نوع_اري_نوع": "llvm2py.ir.type.ArrayType",
    "لفم_2_بي_ير_نوع_بتر_نوع": "llvm2py.ir.type.PtrType",
    "لفم_2_بي_ير_نوع_تارجيت_يكستينسيون_نوع": "llvm2py.ir.type.TargetExtensionType",
    "لفم_2_بي_ير_نوع_توكين_نوع": "llvm2py.ir.type.TokenType",
    "لفم_2_بي_ير_نوع_ستروكتور_نوع": "llvm2py.ir.type.StructureType",
    "لفم_2_بي_ير_نوع_فونكتيون_نوع": "llvm2py.ir.type.FunctionType",
    "لفم_2_بي_ير_نوع_فويد_نوع": "llvm2py.ir.type.VoidType",
    "لفم_2_بي_ير_نوع_فيكتور_نوع": "llvm2py.ir.type.VectorType",
    "لفم_2_بي_ير_نوع_لابيل_نوع": "llvm2py.ir.type.LabelType",
    "لفم_2_بي_ير_نوع_ميتاداتا_نوع": "llvm2py.ir.type.MetadataType",
    "لفم_2_بي_ير_نوع_وباكوي_نوع": "llvm2py.ir.type.OpaqueType",
    "لفم_2_بي_ير_نوع_ينتيجير_نوع": "llvm2py.ir.type.IntegerType",
    "لفم_2_بي_ير_ينستروكتيون_F_كمب": "llvm2py.ir.instruction.FCmp",
    "لفم_2_بي_ير_ينستروكتيون_I_كمب": "llvm2py.ir.instruction.ICmp",
    "لفم_2_بي_ير_ينستروكتيون_أدرج_قيمة": "llvm2py.ir.instruction.InsertValue",
    "لفم_2_بي_ير_ينستروكتيون_أدرج_يليمينت": "llvm2py.ir.instruction.InsertElement",
    "لفم_2_بي_ير_ينستروكتيون_اتوميك_رمو": "llvm2py.ir.instruction.AtomicRmw",
    "لفم_2_بي_ير_ينستروكتيون_استدعاء": "llvm2py.ir.instruction.Call",
    "لفم_2_بي_ير_ينستروكتيون_استدعاء_بر": "llvm2py.ir.instruction.CallBr",
    "لفم_2_بي_ير_ينستروكتيون_الوكا": "llvm2py.ir.instruction.Alloca",
    "لفم_2_بي_ير_ينستروكتيون_بر": "llvm2py.ir.instruction.Br",
    "لفم_2_بي_ير_ينستروكتيون_بين_وب": "llvm2py.ir.instruction.BinOp",
    "لفم_2_بي_ير_ينستروكتيون_جلب_يليمينت_بتر": "llvm2py.ir.instruction.GetElementPtr",
    "لفم_2_بي_ير_ينستروكتيون_حمّل": "llvm2py.ir.instruction.Load",
    "لفم_2_بي_ير_ينستروكتيون_ريت": "llvm2py.ir.instruction.Ret",
    "لفم_2_بي_ير_ينستروكتيون_ريسوم": "llvm2py.ir.instruction.Resume",
    "لفم_2_بي_ير_ينستروكتيون_ستور": "llvm2py.ir.instruction.Store",
    "لفم_2_بي_ير_ينستروكتيون_سويتش": "llvm2py.ir.instruction.Switch",
    "لفم_2_بي_ير_ينستروكتيون_سيليكت": "llvm2py.ir.instruction.Select",
    "لفم_2_بي_ير_ينستروكتيون_شوفل_فيكتور": "llvm2py.ir.instruction.ShuffleVector",
    "لفم_2_بي_ير_ينستروكتيون_فا_ارج": "llvm2py.ir.instruction.VaArg",
    "لفم_2_بي_ير_ينستروكتيون_فريز": "llvm2py.ir.instruction.Freeze",
    "لفم_2_بي_ير_ينستروكتيون_في": "llvm2py.ir.instruction.Phi",
    "لفم_2_بي_ير_ينستروكتيون_فينك": "llvm2py.ir.instruction.Fence",
    "لفم_2_بي_ير_ينستروكتيون_كاتش_حشو": "llvm2py.ir.instruction.CatchPad",
    "لفم_2_بي_ير_ينستروكتيون_كاتش_ريت": "llvm2py.ir.instruction.CatchRet",
    "لفم_2_بي_ير_ينستروكتيون_كاتش_سويتش": "llvm2py.ir.instruction.CatchSwitch",
    "لفم_2_بي_ير_ينستروكتيون_كلينوب_حشو": "llvm2py.ir.instruction.CleanupPad",
    "لفم_2_بي_ير_ينستروكتيون_كلينوب_ريت": "llvm2py.ir.instruction.CleanupRet",
    "لفم_2_بي_ير_ينستروكتيون_كمب_كستشج": "llvm2py.ir.instruction.CmpXchg",
    "لفم_2_بي_ير_ينستروكتيون_كونفيرسيون": "llvm2py.ir.instruction.Conversion",
    "لفم_2_بي_ير_ينستروكتيون_لاندينج_حشو": "llvm2py.ir.instruction.LandingPad",
    "لفم_2_بي_ير_ينستروكتيون_وناري_وب": "llvm2py.ir.instruction.UnaryOp",
    "لفم_2_بي_ير_ينستروكتيون_ونريتشيبل": "llvm2py.ir.instruction.Unreacheble",
    "لفم_2_بي_ير_ينستروكتيون_يكستراكت_قيمة": "llvm2py.ir.instruction.ExtractValue",
    "لفم_2_بي_ير_ينستروكتيون_يكستراكت_يليمينت": "llvm2py.ir.instruction.ExtractElement",
    "لفم_2_بي_ير_ينستروكتيون_ينديريكت_بر": "llvm2py.ir.instruction.IndirectBr",
    "لفم_2_بي_ير_ينستروكتيون_ينفوك": "llvm2py.ir.instruction.Invoke",
    "لفم_2_بي_ير_ينوم_ثريد_لوكال": "llvm2py.ir.enum.ThreadLocal",
    "لفم_2_بي_ير_ينوم_فيسيبيليتي_أنواع": "llvm2py.ir.enum.VisibilityTypes",
    "لفم_2_بي_ير_ينوم_كالينج_كونف": "llvm2py.ir.enum.CallingConv",
    "لفم_2_بي_ير_ينوم_لينكاج_نوع": "llvm2py.ir.enum.LinkageType",
    "لفم_2_بي_ير_ينوم_ورديرينج": "llvm2py.ir.enum.Ordering",
    "لفم_2_بي_ير_ينوم_وناميد_ادر": "llvm2py.ir.enum.UnnamedAddr",
}

LLVM2PY_CONSTS = {
}

IMPORT_MODULES = ['llvm2py', 'llvm2py.ir.block', 'llvm2py.ir.enum', 'llvm2py.ir.function', 'llvm2py.ir.global_object', 'llvm2py.ir.global_variable', 'llvm2py.ir.instruction', 'llvm2py.ir.module', 'llvm2py.ir.support', 'llvm2py.ir.type', 'llvm2py.ir.value']
IMPORT_CHECK = r"(?<![\w.])(?:llvm2py)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LLVM2PY_HELP = [
    "# llvm2py - مكتبة llvm2py للغة APL",
]

_LLVM2PY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _llvm2py_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LLVM2PY_CONSTS:
        return LLVM2PY_CONSTS[word]
    if word in LLVM2PY_FUNCS:
        return LLVM2PY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LLVM2PY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LLVM2PY_TOKEN.sub(_llvm2py_replace, text)
