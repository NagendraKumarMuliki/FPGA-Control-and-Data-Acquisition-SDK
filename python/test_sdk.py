from fpga_sdk import FPGADevice

device = FPGADevice()

# Open FPGA device
if device.open():

    try:
        print("FPGA Device Opened Successfully")

        # Start acquisition
        device.start()

        # Read FPGA status
        print(
            "FPGA Status:",
            device.get_status()
        )

        # Acquire 16 samples
        samples = device.read_samples(16)

        print(
            "Samples Acquired:",
            len(samples)
        )

        print(
            "Sample Data:",
            *samples
        )

        # Stop acquisition
        device.stop()

        print(
            "FPGA Status After Stop:",
            device.get_status()
        )

    finally:
        device.close()
        print("FPGA Device Closed")

else:
    print("Failed to open FPGA device")