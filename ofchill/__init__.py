# The contact-rewet beta is computed with CoolProp in Python and enters the network config, so the property
# version changes results. OpenFLUME 0.5.0's equations of state match CoolProp 7.2.0 (requirements-v050.txt).
import CoolProp as _CoolProp

if _CoolProp.__version__ != "7.2.0":
    raise ImportError(f"ofchill needs CoolProp 7.2.0 (requirements-v050.txt); found {_CoolProp.__version__}")
