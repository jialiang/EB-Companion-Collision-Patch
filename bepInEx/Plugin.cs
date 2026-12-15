using BepInEx;
using BepInEx.Logging;
using BepInEx.Unity.IL2CPP;
using HarmonyLib;
using UnityEngine.AI;

namespace CompanionCollision;

[BepInPlugin("author.esotericebb.companioncollision", "Companion Collision Patch", "1.0.0")]
public class Plugin : BasePlugin
{
    private const int Priority = 0;
    private const float Radius = 0.3f;

    private static ManualLogSource log;

    public override void Load()
    {
        log = Log;

        Harmony.CreateAndPatchAll(typeof(Plugin));
    }

    [HarmonyPostfix]
    [HarmonyPatch(typeof(PC), nameof(PC.Start))]
    private static void AfterClericStart(PC __instance)
    {
        var agent = __instance.GetComponent<NavMeshAgent>();
        if (agent == null) return;

        log.LogInfo($"Cleric priority {agent.avoidancePriority} to {Priority}");
        agent.avoidancePriority = Priority;

        SetRadius(agent, "Cleric");
    }

    [HarmonyPostfix]
    [HarmonyPatch(typeof(Companion), nameof(Companion.Start))]
    private static void AfterCompanionStart(Companion __instance)
    {
        var agent = __instance.GetComponent<NavMeshAgent>();
        if (agent == null) return;

        SetRadius(agent, __instance.name);
    }

    private static void SetRadius(NavMeshAgent agent, string owner)
    {
        log.LogInfo($"{owner} radius {agent.radius} to {Radius}");
        agent.radius = Radius;
    }
}
