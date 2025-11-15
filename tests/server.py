#!/usr/bin/env python3
'''
Created on 20170119
Update on 20251115
@author: Eduardo Pagotto
'''

import logging
import os
import sys
from zencomm import setup_queue_logging

sys.path.append(os.path.join(os.getcwd(), '.'))

from zenrpc.syn import RPC_Server

logger_listern = setup_queue_logging('./log/server.log')
logger = logging.getLogger('server')

class ServerRPC(RPC_Server):
    def __init__(self, url: str, server_timeout : float, listerns: int):
        super().__init__(url, server_timeout, listerns)

    def set_nome(self, nome: str):
        self.nome = nome

    def get_nome(self):
        return self.nome

    def teste(self, nome):
        logger.info(f"Methodo TESTE recebido com {nome}")
        return "MSG_RECEBIDA_OK!!!!"

def main():
    server = ServerRPC('unix:///tmp/teste0.sock', 20.0, 15)
    server.execute()

if __name__ == '__main__':
    main()
