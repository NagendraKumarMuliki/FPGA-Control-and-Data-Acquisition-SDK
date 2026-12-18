import ctypes

from .bindings import sdk


class FPGADevice:

    def open(self):
        return sdk.fpga_open()

    def close(self):
        sdk.fpga_close()

    def get_status(self):
        return sdk.fpga_get_status()

    def read_register(self, address):
        return sdk.fpga_read_register(address)

    def write_register(self, address, value):
        sdk.fpga_write_register(address, value)

    def start(self):
        sdk.fpga_write_register(
            0x00,
            0x01
        )

    def stop(self):
        sdk.fpga_write_register(
            0x00,
            0x02
        )

    def read_samples(self, count):

        if not isinstance(count, int) or isinstance(count, bool):
            raise TypeError("Sample count must be an integer")

        if count <= 0 or count > 1000000:
            raise ValueError("Invalid sample count")

        # Allocate a buffer for sample data
        buffer = (ctypes.c_uint8 * count)()

        # Call C++ SDK through the DLL
        sdk.fpga_acquire_samples(
            buffer,
            count
        )

        # Convert the buffer into a Python list
        return list(buffer)