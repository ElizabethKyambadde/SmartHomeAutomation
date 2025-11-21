
class Device:
    def __init__(self, name, location):
        self.name = name
        self.location = location
        self.status = "off"

    def turn_on(self):
        self.status = "on"
        print(self.name, "in", self.location, "is ON")

    def turn_off(self):
        self.status = "off"
        print(self.name, "in", self.location, "is OFF")

    def __str__(self):
        return self.name + " in " + self.location + " is " + self.status


class Light(Device):
    def __init__(self, name, location, brightness=100):
        super().__init__(name, location)
        self.brightness = brightness

    def __str__(self):
        return self.name + " in " + self.location + " is " + self.status + ", Brightness: " + str(self.brightness) + "%"


class Thermostat(Device):
    def __init__(self, name, location, temperature=72):
        super().__init__(name, location)
        self.temperature = temperature

    def __str__(self):
        return self.name + " in " + self.location + " is " + self.status + ", Temp: " + str(self.temperature)


class SecurityCamera(Device):
    def __init__(self, name, location):
        super().__init__(name, location)
        self.recording = False

    def turn_on(self):
        self.status = "on"
        self.recording = True
        print(self.name, "in", self.location, "is RECORDING")

    def turn_off(self):
        self.status = "off"
        self.recording = False
        print(self.name, "in", self.location, "stopped recording")

    def __str__(self):
        return self.name + " in " + self.location + " is " + ("Recording" if self.recording else "Idle")


class SmartDoor(Device):
    def __init__(self, name, location, code="1234"):
        super().__init__(name, location)
        self.locked = True
        self.__code = code

    def lock(self):
        self.locked = True
        print(self.name, "is LOCKED")

    def unlock(self, code):
        if code == self.__code:
            self.locked = False
            print(self.name, "is UNLOCKED")
        else:
            print("Wrong code!")

    def __str__(self):
        return self.name + " in " + self.location + " is " + ("Locked" if self.locked else "Unlocked")


class HomeAutomationSystem:
    def __init__(self):
        self.devices = []

    def add_device(self, device):
        self.devices.append(device)

    def list_devices(self):
        for d in self.devices:
            print(d)

    def set_mode(self, mode):
        if mode == "Night":
            print("Night Mode: turning off lights and locking doors")
            for d in self.devices:
                if isinstance(d, Light):
                    d.turn_off()
                if isinstance(d, SmartDoor):
                    d.lock()
        elif mode == "Vacation":
            print("Vacation Mode: turning off everything except cameras")
            for d in self.devices:
                if isinstance(d, SecurityCamera):
                    d.turn_on()
                else:
                    d.turn_off()


# Simple user interaction
if __name__ == "__main__":
    system = HomeAutomationSystem()
    system.add_device(Light("Living Room Light", "Living Room"))
    system.add_device(Thermostat("Bedroom Thermostat", "Bedroom"))
    system.add_device(SmartDoor("Front Door", "Entrance"))
    system.add_device(SecurityCamera("Main Camera", "Living Room"))

    while True:
        print("\nOptions:")
        print("1. List devices")
        print("2. Turn all on")
        print("3. Turn all off")
        print("4. Set mode (Night/Vacation)")
        print("5. Exit")

        choice = input("Choose: ")
        if choice == "1":
            system.list_devices()
        elif choice == "2":
            for d in system.devices:
                d.turn_on()
        elif choice == "3":
            for d in system.devices:
                d.turn_off()
        elif choice == "4":
            mode = input("Enter mode: ")
            system.set_mode(mode)
        elif choice == "5":
            break
        else:
            print("Invalid choice")
