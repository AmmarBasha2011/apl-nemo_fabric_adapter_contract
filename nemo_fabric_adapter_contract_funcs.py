"""مولّد تلقائياً — مكتبة nemo_fabric_adapter_contract لـ APL.

مكتبة nemo_fabric_adapter_contract للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية nemo_fabric_adapter_contract، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NEMO_FABRIC_ADAPTER_CONTRACT_FUNCS = {
    "نيمو_فابريك_ادابتير_كونتراكت_بيدانتيك_سوبورت_ضبط_بيدانتيك_يكستينسيونس": "nemo_fabric_adapter_contract.pydantic_support.set_pydantic_extensions",
    "نيمو_فابريك_ادابتير_كونتراكت_بيدانتيك_سوبورت_نوع_ادابتير": "nemo_fabric_adapter_contract.pydantic_support.type_adapter",
    "نيمو_فابريك_ادابتير_كونتراكت_بيدانتيك_سوبورت_يكستينسيون_ستشيما": "nemo_fabric_adapter_contract.pydantic_support.extension_schema",
    "نيمو_فابريك_ادابتير_كونتراكت_سكيلس_حمّل_ديريكتوريس": "nemo_fabric_adapter_contract.skills.load_directories",
    "نيمو_فابريك_ادابتير_كونتراكت_سكيلس_دوبليكات_ريكورد": "nemo_fabric_adapter_contract.skills.DuplicateRecord",
    "نيمو_فابريك_ادابتير_كونتراكت_سكيلس_ديريكتوري_حمّل": "nemo_fabric_adapter_contract.skills.DirectoryLoad",
    "نيمو_فابريك_ادابتير_كونتراكت_سكيلس_ديسكوفيري_روليس": "nemo_fabric_adapter_contract.skills.DiscoveryRules",
    "نيمو_فابريك_ادابتير_كونتراكت_سكيلس_ريبورت_بلوك": "nemo_fabric_adapter_contract.skills.report_block",
    "نيمو_فابريك_ادابتير_كونتراكت_سكيلس_سكيبيد_كانديدات": "nemo_fabric_adapter_contract.skills.SkippedCandidate",
    "نيمو_فابريك_ادابتير_كونتراكت_سكيلس_سكيل_حمّل_خطأ": "nemo_fabric_adapter_contract.skills.SkillLoadError",
    "نيمو_فابريك_ادابتير_كونتراكت_سكيلس_فاوند_سكيل": "nemo_fabric_adapter_contract.skills.FoundSkill",
    "نيمو_فابريك_ادابتير_كونتراكت_سكيلس_فرونت_ماتير_ريدير": "nemo_fabric_adapter_contract.skills.front_matter_reader",
    "نيمو_فابريك_ادابتير_كونتراكت_سكيلس_كانديدات_معلومات": "nemo_fabric_adapter_contract.skills.CandidateInfo",
    "نيمو_فابريك_ادابتير_كونتراكت_سكيلس_لوديد_سكيل": "nemo_fabric_adapter_contract.skills.LoadedSkill",
    "نيمو_فابريك_ادابتير_كونتراكت_سكيلس_وارن": "nemo_fabric_adapter_contract.skills.warn",
    "نيمو_فابريك_ادابتير_كونتراكت_موديلس_O_اوث_توكين_يندبوينت_اوث_ميثود": "nemo_fabric_adapter_contract.models.OAuthTokenEndpointAuthMethod",
    "نيمو_فابريك_ادابتير_كونتراكت_موديلس_اجينت_إعداد": "nemo_fabric_adapter_contract.models.AgentConfig",
    "نيمو_فابريك_ادابتير_كونتراكت_موديلس_اجينت_ارتيفاكت": "nemo_fabric_adapter_contract.models.AgentArtifact",
    "نيمو_فابريك_ادابتير_كونتراكت_موديلس_اجينت_تول_ديفينيتيون": "nemo_fabric_adapter_contract.models.AgentToolDefinition",
    "نيمو_فابريك_ادابتير_كونتراكت_موديلس_اجينت_تولس_إعداد": "nemo_fabric_adapter_contract.models.AgentToolsConfig",
    "نيمو_فابريك_ادابتير_كونتراكت_موديلس_اجينت_رونتيم_إعداد": "nemo_fabric_adapter_contract.models.AgentRuntimeConfig",
    "نيمو_فابريك_ادابتير_كونتراكت_موديلس_اجينت_سكيل_إعداد": "nemo_fabric_adapter_contract.models.AgentSkillConfig",
    "نيمو_فابريك_ادابتير_كونتراكت_موديلس_اجينت_شغّل_خطأ": "nemo_fabric_adapter_contract.models.AgentRunError",
    "نيمو_فابريك_ادابتير_كونتراكت_موديلس_اجينت_شغّل_ريكويست": "nemo_fabric_adapter_contract.models.AgentRunRequest",
    "نيمو_فابريك_ادابتير_كونتراكت_موديلس_اجينت_شغّل_ستاتوس": "nemo_fabric_adapter_contract.models.AgentRunStatus",
    "نيمو_فابريك_ادابتير_كونتراكت_موديلس_اجينت_شغّل_نتيجة": "nemo_fabric_adapter_contract.models.AgentRunResult",
    "نيمو_فابريك_ادابتير_كونتراكت_موديلس_اجينت_كونتراكت_بلوك": "nemo_fabric_adapter_contract.models.AgentContractBlock",
    "نيمو_فابريك_ادابتير_كونتراكت_موديلس_اجينت_كونتراكت_بلوك_ضبط_يكستينسيونس": "nemo_fabric_adapter_contract.models.AgentContractBlock.set_extensions",
    "نيمو_فابريك_ادابتير_كونتراكت_موديلس_اجينت_مكب_إعداد": "nemo_fabric_adapter_contract.models.AgentMcpConfig",
    "نيمو_فابريك_ادابتير_كونتراكت_موديلس_اجينت_مكب_سيرفير_إعداد": "nemo_fabric_adapter_contract.models.AgentMcpServerConfig",
    "نيمو_فابريك_ادابتير_كونتراكت_موديلس_اجينت_موديل_إعداد": "nemo_fabric_adapter_contract.models.AgentModelConfig",
    "نيمو_فابريك_ادابتير_كونتراكت_موديلس_اجينت_هارنيس_إعداد": "nemo_fabric_adapter_contract.models.AgentHarnessConfig",
    "نيمو_فابريك_ادابتير_كونتراكت_موديلس_اجينت_وركفلو_إعداد": "nemo_fabric_adapter_contract.models.AgentWorkflowConfig",
    "نيمو_فابريك_ادابتير_كونتراكت_موديلس_اجينت_وركفلو_ينتريبوينت_إعداد": "nemo_fabric_adapter_contract.models.AgentWorkflowEntrypointConfig",
    "نيمو_فابريك_ادابتير_كونتراكت_موديلس_اجينت_وساج": "nemo_fabric_adapter_contract.models.AgentUsage",
    "نيمو_فابريك_ادابتير_كونتراكت_موديلس_اجينت_ينستروكتيون_إعداد": "nemo_fabric_adapter_contract.models.AgentInstructionConfig",
    "نيمو_فابريك_ادابتير_كونتراكت_موديلس_اجينت_ينستروكتيونس_إعداد": "nemo_fabric_adapter_contract.models.AgentInstructionsConfig",
    "نيمو_فابريك_ادابتير_كونتراكت_موديلس_ادابتير_تشيك_ريكويست": "nemo_fabric_adapter_contract.models.AdapterCheckRequest",
    "نيمو_فابريك_ادابتير_كونتراكت_موديلس_ادابتير_تشيك_نتيجة": "nemo_fabric_adapter_contract.models.AdapterCheckResult",
    "نيمو_فابريك_ادابتير_كونتراكت_موديلس_ارتيفاكت_ريف": "nemo_fabric_adapter_contract.models.ArtifactRef",
    "نيمو_فابريك_ادابتير_كونتراكت_موديلس_ارتيفاكت_مانيفيست": "nemo_fabric_adapter_contract.models.ArtifactManifest",
    "نيمو_فابريك_ادابتير_كونتراكت_موديلس_بوندليد_سكيلس": "nemo_fabric_adapter_contract.models.BundledSkills",
    "نيمو_فابريك_ادابتير_كونتراكت_موديلس_رونتيم_تيليميتري_كونتيكست": "nemo_fabric_adapter_contract.models.RuntimeTelemetryContext",
    "نيمو_فابريك_ادابتير_كونتراكت_موديلس_رونتيم_كونتيكست": "nemo_fabric_adapter_contract.models.RuntimeContext",
    "نيمو_فابريك_ادابتير_كونتراكت_موديلس_سكيل_ديريكتوري": "nemo_fabric_adapter_contract.models.SkillDirectory",
    "نيمو_فابريك_ادابتير_كونتراكت_موديلس_سيسيون_ريف": "nemo_fabric_adapter_contract.models.SessionRef",
    "نيمو_فابريك_ادابتير_كونتراكت_موديلس_كونترول_لوكاتيون": "nemo_fabric_adapter_contract.models.ControlLocation",
    "نيمو_فابريك_ادابتير_كونتراكت_موديلس_مكب_O_اوث_2_إعداد": "nemo_fabric_adapter_contract.models.McpOAuth2Config",
    "نيمو_فابريك_ادابتير_كونتراكت_موديلس_مكب_سيرفيك_اكاونت_إعداد": "nemo_fabric_adapter_contract.models.McpServiceAccountConfig",
    "نيمو_فابريك_ادابتير_كونتراكت_موديلس_ينفيرونمينت_هاندل": "nemo_fabric_adapter_contract.models.EnvironmentHandle",
    "نيمو_فابريك_ادابتير_كونتراكت_موديلس_ينفيرونمينت_ونيرشيب": "nemo_fabric_adapter_contract.models.EnvironmentOwnership",
}

NEMO_FABRIC_ADAPTER_CONTRACT_CONSTS = {
    "نيمو_فابريك_ادابتير_كونتراكت_سكيلس_SKILL_FILE": "nemo_fabric_adapter_contract.skills.SKILL_FILE",
    "نيمو_فابريك_ادابتير_كونتراكت_موديلس_O_اوث_توكين_يندبوينت_اوث_ميثود_NONE": "nemo_fabric_adapter_contract.models.OAuthTokenEndpointAuthMethod.NONE",
    "نيمو_فابريك_ادابتير_كونتراكت_موديلس_O_اوث_توكين_يندبوينت_اوث_ميثود_كلينت_سيكريت_BASIC": "nemo_fabric_adapter_contract.models.OAuthTokenEndpointAuthMethod.CLIENT_SECRET_BASIC",
    "نيمو_فابريك_ادابتير_كونتراكت_موديلس_O_اوث_توكين_يندبوينت_اوث_ميثود_كلينت_سيكريت_POST": "nemo_fabric_adapter_contract.models.OAuthTokenEndpointAuthMethod.CLIENT_SECRET_POST",
    "نيمو_فابريك_ادابتير_كونتراكت_موديلس_اجينت_شغّل_ستاتوس_سوكسيديد": "nemo_fabric_adapter_contract.models.AgentRunStatus.SUCCEEDED",
    "نيمو_فابريك_ادابتير_كونتراكت_موديلس_اجينت_شغّل_ستاتوس_فيليد": "nemo_fabric_adapter_contract.models.AgentRunStatus.FAILED",
    "نيمو_فابريك_ادابتير_كونتراكت_موديلس_اجينت_شغّل_ستاتوس_كانسيليد": "nemo_fabric_adapter_contract.models.AgentRunStatus.CANCELLED",
    "نيمو_فابريك_ادابتير_كونتراكت_موديلس_كونترول_لوكاتيون_IN_ENV_كونترول": "nemo_fabric_adapter_contract.models.ControlLocation.IN_ENV_CONTROL",
    "نيمو_فابريك_ادابتير_كونتراكت_موديلس_كونترول_لوكاتيون_يكستيرنال_كونترول": "nemo_fabric_adapter_contract.models.ControlLocation.EXTERNAL_CONTROL",
    "نيمو_فابريك_ادابتير_كونتراكت_موديلس_ينفيرونمينت_ونيرشيب_فابريك_OWNED": "nemo_fabric_adapter_contract.models.EnvironmentOwnership.FABRIC_OWNED",
    "نيمو_فابريك_ادابتير_كونتراكت_موديلس_ينفيرونمينت_ونيرشيب_كالير_OWNED": "nemo_fabric_adapter_contract.models.EnvironmentOwnership.CALLER_OWNED",
    "نيمو_فابريك_ادابتير_كونتراكت_ميتاداتا_MAX_تارجيتس": "nemo_fabric_adapter_contract.metadata.MAX_TARGETS",
    "نيمو_فابريك_ادابتير_كونتراكت_ميتاداتا_MAX_ريكورد_BYTES": "nemo_fabric_adapter_contract.metadata.MAX_RECORD_BYTES",
    "نيمو_فابريك_ادابتير_كونتراكت_ميتاداتا_MAX_ميتاداتا_FILES": "nemo_fabric_adapter_contract.metadata.MAX_METADATA_FILES",
    "نيمو_فابريك_ادابتير_كونتراكت_ميتاداتا_MAX_هيدير_BYTES": "nemo_fabric_adapter_contract.metadata.MAX_HEADER_BYTES",
    "نيمو_فابريك_ادابتير_كونتراكت_ميتاداتا_كوليكتيون_ثوانٍ": "nemo_fabric_adapter_contract.metadata.COLLECTION_SECONDS",
    "نيمو_فابريك_ادابتير_كونتراكت_يفيدينك_MAX_ريبورت_BYTES": "nemo_fabric_adapter_contract.evidence.MAX_REPORT_BYTES",
    "نيمو_فابريك_ادابتير_كونتراكت_يفيدينك_MAX_ينتريس": "nemo_fabric_adapter_contract.evidence.MAX_ENTRIES",
    "نيمو_فابريك_ادابتير_كونتراكت_يفيدينك_MAX_ينفيرونمينتس": "nemo_fabric_adapter_contract.evidence.MAX_ENVIRONMENTS",
}

IMPORT_MODULES = ['nemo_fabric_adapter_contract', 'nemo_fabric_adapter_contract.evidence', 'nemo_fabric_adapter_contract.metadata', 'nemo_fabric_adapter_contract.models', 'nemo_fabric_adapter_contract.pydantic_support', 'nemo_fabric_adapter_contract.skills']
IMPORT_CHECK = r"(?<![\w.])(?:nemo_fabric_adapter_contract)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NEMO_FABRIC_ADAPTER_CONTRACT_HELP = [
    "# nemo_fabric_adapter_contract - مكتبة nemo_fabric_adapter_contract للغة APL",
]

_NEMO_FABRIC_ADAPTER_CONTRACT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nemo_fabric_adapter_contract_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NEMO_FABRIC_ADAPTER_CONTRACT_CONSTS:
        return NEMO_FABRIC_ADAPTER_CONTRACT_CONSTS[word]
    if word in NEMO_FABRIC_ADAPTER_CONTRACT_FUNCS:
        return NEMO_FABRIC_ADAPTER_CONTRACT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NEMO_FABRIC_ADAPTER_CONTRACT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NEMO_FABRIC_ADAPTER_CONTRACT_TOKEN.sub(_nemo_fabric_adapter_contract_replace, text)
