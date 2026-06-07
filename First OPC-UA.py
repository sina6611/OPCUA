import asyncio
from asyncua import Server

async def serv():

    server = Server()

    await server.init()

    server.set_endpoint("opc.tcp://localhost:4840/freeopcua/server/")

    idx = await server.register_namespace("http://examples.freeopcua.github.io")

    objects = server.nodes.objects

    maschine1 = await objects.add_object(idx, "Maschine1")

    temp1 = await maschine1.add_variable(idx, "Temperature", 25.0)

    await temp1.set_writable()

    print("Server is running...")

    async with server:

        t = 25.0

        while True:
            await asyncio.sleep(1)

            t = round(t + 0.5, 1)

            if t > 40.0:
                t = 25.0

            await temp1.write_value(t)

            print(f"Temperature: {t}")

asyncio.run(serv())