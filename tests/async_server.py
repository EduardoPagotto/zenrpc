#!/usr/bin/env python3
'''
Created on 20241001
Update on 20251115
@author: Eduardo Pagotto
'''

import asyncio
import logging
import os
import signal
import sys

from zencomm import setup_queue_logging

sys.path.append(os.path.join(os.getcwd(), '.'))

from zenrpc.asy import RPC_Server

URL = 'unix:///tmp/teste0.sock'

logger_listern = setup_queue_logging('./log/async_server.log')
logger = logging.getLogger('async_server')

class ServerRPC(RPC_Server):
    def __init__(self, url: str):
        super().__init__(url)

    async def teste(self, nome):
        logger.info(f"Methodo TESTE recebido com {nome}")
        return "MSG_RECEBIDA_OK!!!!"


async def main():
    logger.info("server start.")

    # Set up a signal handler for graceful shutdown
    loop = asyncio.get_running_loop()
    stop_event = asyncio.Event()

    def signal_handler():
        #self.log.warning("Shutdown signal received...")
        stop_event.set()

    loop.add_signal_handler(signal.SIGINT, signal_handler)
    loop.add_signal_handler(signal.SIGTERM, signal_handler)

    server = ServerRPC(URL)
    await server.execute(stop_event)

    logger.info("server stop.")

if __name__ == "__main__":
    asyncio.run(main())
