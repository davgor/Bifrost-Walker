using UnrealBuildTool;

public class BifrostWalkerEditorTarget : TargetRules
{
    public BifrostWalkerEditorTarget(TargetInfo Target) : base(Target)
    {
        Type = TargetType.Editor;
        DefaultBuildSettings = BuildSettingsVersion.V8;
        IncludeOrderVersion = EngineIncludeOrderVersion.Unreal5_9;
        ExtraModuleNames.Add("BifrostWalker");
    }
}
