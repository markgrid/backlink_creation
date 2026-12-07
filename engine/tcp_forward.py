"""Relay a TCP port inside the container: 0.0.0.0:<listen> -> 127.0.0.1:<target>.

Current Chrome ignores --remote-debugging-address and only listens on 127.0.0.1, so a Docker port mapping can't reach
its DevTools port directly. ./claude-signup.sh runs this next to Chrome; the host side stays bound to 127.0.0.1.
    python -m engine.tcp_forward 9223 9222
"""
import asyncio, sys


async def pipe(r, w):
    try:
        while data := await r.read(65536):
            w.write(data)
            await w.drain()
    except (ConnectionError, asyncio.CancelledError):
        pass
    finally:
        w.close()


async def handle(cr, cw, target):
    try:
        tr, tw = await asyncio.open_connection("127.0.0.1", target)
    except OSError:
        cw.close()
        return
    await asyncio.gather(pipe(cr, tw), pipe(tr, cw))


async def main(listen: int, target: int):
    srv = await asyncio.start_server(lambda r, w: handle(r, w, target), "0.0.0.0", listen)
    async with srv:
        await srv.serve_forever()


if __name__ == "__main__":
    asyncio.run(main(int(sys.argv[1]), int(sys.argv[2])))
