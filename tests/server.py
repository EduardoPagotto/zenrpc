#!/usr/bin/env python3
'''
Created on 20170119
Update on 20251115
@author: Eduardo Pagotto
'''

import logging

from zencomm import setup_queue_logging

import os
import sys
sys.path.append(os.path.join(os.getcwd(), '.'))

from zenrpc.syn import RPC_Server

logger_listern = setup_queue_logging('./log/server.log')
logger = logging.getLogger('server')

# class ServerRPC(object):
#     def __init__(self, url: str):

#         url_parser = urlparse(url)
#         sock = socket_server(url_parser, 10.0, 15) # to aqui é de espera de conexao

#         self.killer = GracefulKiller()
#         self.service = ServiceServer(sock, Responser(self))
#         self.service.start()

#     def execute(self):
#         cycle = 0
#         while not self.service.done:

#             logger.info('cycle:%d connections:%d', cycle, len(self.service.lista))
#             cycle += 1
#             time.sleep(5)

#             self.service.garbage()

#             if self.killer.kill_now is True:
#                 self.service.sock.close()
#                 self.service.stop()
#                 break

#         self.service.join()


#     def set_nome(self, nome: str):
#         self.nome = nome

#     def get_nome(self):
#         return self.nome

#     def teste(self, nome):
#         logger.info(f"Methodo TESTE recebido com {nome}")
#         return "MSG_RECEBIDA_OK!!!!"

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
