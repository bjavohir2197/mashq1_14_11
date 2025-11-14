class SmartDevice:
    def __init__(self, name, restricted=False):
        self.name = name
        self.__state = "off"    
        self.restricted = restricted 

    def turn_on(self):
        self.__state = "on"

    def turn_off(self):
        self.__state = "off"

    def get_state(self):
        return self.__state


class SmartHome:
    def __init__(self):
        self.devices = []

    def add_device(self, device: SmartDevice):
        self.devices.append(device)

    def control_device(self, user, device_name, action):
        for d in self.devices:
            if d.name == device_name:

              
                if isinstance(user, Guest) and d.restricted:
                    print(f"❌ Guest foydalanuvchi '{device_name}' qurilmasiga kira olmaydi!")
                    return

                if action == "on":
                    d.turn_on()
                elif action == "off":
                    d.turn_off()

                print(f"✔ {device_name} {action} qilindi.")
                return

        print("❗ Bunday qurilma topilmadi.")


class User:
    pass


class Guest(User):
    pass


home = SmartHome()

light = SmartDevice("Chiroq")
camera = SmartDevice("Xavfsizlik kamerasi", restricted=True)

home.add_device(light)
home.add_device(camera)

admin = User()
guest = Guest()

print("\n--- Admin boshqaruvi ---")
home.control_device(admin, "Chiroq", "on")
home.control_device(admin, "Xavfsizlik kamerasi", "on")

print("\n--- Guest boshqaruvi ---")
home.control_device(guest, "Chiroq", "off")
home.control_device(guest, "Xavfsizlik kamerasi", "off")
