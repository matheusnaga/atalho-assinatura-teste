"""Gera um atalho fictício com dois gatilhos (iOS/macOS 27)."""
import datetime
import plistlib
import uuid


def novo_id():
    return str(uuid.uuid4()).upper()


def gatilho(identificador, parametros):
    return {
        "WFTriggerIdentifier": identificador,
        "WFTriggerSerializedParameters": parametros,
        "WFTriggerUUID": novo_id(),
    }


atalho = {
    "WFWorkflowMinimumClientVersion": 900,
    "WFWorkflowMinimumClientVersionString": "900",
    "WFWorkflowClientVersion": "2700",
    "WFWorkflowIcon": {
        "WFWorkflowIconStartColor": 463140863,
        "WFWorkflowIconGlyphNumber": 59511,
    },
    "WFWorkflowImportQuestions": [],
    "WFWorkflowTypes": [],
    "WFWorkflowInputContentItemClasses": [],
    "WFWorkflowHasOutputFallback": False,
    "WFWorkflowActions": [
        {
            "WFWorkflowActionIdentifier": "is.workflow.actions.notification",
            "WFWorkflowActionParameters": {
                "WFNotificationActionTitle": "Teste",
                "WFNotificationActionBody": "A automação funcionou",
                "UUID": novo_id(),
            },
        }
    ],
    "WFWorkflowTriggers": [
        gatilho("WFLowPowerModeTrigger", {"WFLowPowerModeType": "both"}),
        gatilho("WFTimeOfDayTrigger", {"WFTime": datetime.datetime(2026, 12, 29, 10, 0, 0)}),
    ],
}

with open("Teste.xml", "wb") as f:
    plistlib.dump(atalho, f)
