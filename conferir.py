"""Abre um .shortcut assinado e mostra o que restou dentro dele."""
import plistlib
import sys

import lzfse

with open(sys.argv[1], "rb") as f:
    dados = f.read()
print("tamanho:", len(dados), "| cabecalho:", dados[:4])
bruto = lzfse.decompress(dados[dados.index(b"bvx"):])
atalho = plistlib.loads(bruto[bruto.index(b"bplist00"):])
print("versao do cliente:", atalho.get("WFWorkflowClientVersion"))
print("acoes:", [a["WFWorkflowActionIdentifier"] for a in atalho["WFWorkflowActions"]])
print("gatilhos:", atalho.get("WFWorkflowTriggers"))
