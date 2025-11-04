import asyncio
from bleak import BleakScanner, BleakClient

write_characteristic = '19b10001-e8f2-537e-4f6c-d104768a1214'

async def main():
    myDevice = '28:37:2F:60:04:8E'
    devices = await BleakScanner.discover(5.0, return_adv=True)
    for d in devices:
        if(devices[d][1].local_name == 'OKA-0_v0.4'):
            print("Found it")
            myDevice = d

    address = myDevice
    print(address)
    async with BleakClient(address) as client:
        svcs = client.services
        print("Services:")
        for service in svcs:
            print(service)
        while 1:
            input_str = input("Enter string: ")
            bytes_to_send = bytearray(map(ord, input_str))
            await client.write_gatt_char(write_characteristic, bytes_to_send)
            print(f"Sent: {input_str}")


asyncio.run(main())