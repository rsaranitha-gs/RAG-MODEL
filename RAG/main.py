class Hotel:
    def __init__(self, name):
        self.name = name
        self.total_rooms = 20
        self.check_in_time = "2:00 PM"  
        self.check_out_time = "12:00 PM"
        self.amenities = [
            "24-hour reception",
            "Free Wi-Fi",
            "Parking",
            "Daily housekeeping"
        ]
        self.rooms = {
            room_no: {"status": "occupied", "guest": None}
            for room_no in range(101, 121)
        }
        available_rooms = [102, 104, 106, 108, 110, 114, 116, 119]
        for room_no in available_rooms:
            self.rooms[room_no]["status"] = "available"
        self.rooms[101]["guest"] = "Guest A"
        self.rooms[103]["guest"] = "Guest B"
        self.rooms[105]["guest"] = "Guest C"
        self.check_ins_today = 3
        self.check_outs_today = 5
    def check_in(self, room_no, guest_name):
        if room_no not in self.rooms:
            print(f"Room {room_no} does not exist.")
            return
        if self.rooms[room_no]["status"] == "occupied":
            print(f"Room {room_no} is already occupied.")
            return
        self.rooms[room_no]["status"] = "occupied"
        self.rooms[room_no]["guest"] = guest_name
        self.check_ins_today += 1
        print(f"{guest_name} checked into Room {room_no}.")
    def check_out(self, room_no):
        if room_no not in self.rooms:
            print(f"Room {room_no} does not exist.")
            return
        if self.rooms[room_no]["status"] == "available":
            print(f"Room {room_no} is already vacant.")
            return
        guest_name = self.rooms[room_no]["guest"]
        self.rooms[room_no]["status"] = "available"
        self.rooms[room_no]["guest"] = None
        self.check_outs_today += 1
        print(f"{guest_name} checked out of Room {room_no}.")
    def list_available_rooms(self):
        return [r for r, info in self.rooms.items() if info["status"] == "available"]
    def list_occupied_rooms(self):
        return [r for r, info in self.rooms.items() if info["status"] == "occupied"]
    def occupancy_summary(self):
        occupied = len(self.list_occupied_rooms())
        available = len(self.list_available_rooms())
        return occupied, available
    def display_info(self):
        occupied, available = self.occupancy_summary()
        print(f"\n===== {self.name} =====")
        print(f"Total Rooms: {self.total_rooms}")
        print(f"Occupied Rooms: {occupied}")
        print(f"Available Rooms: {available}")
        print(f"Check-in Time: {self.check_in_time}")
        print(f"Check-out Time: {self.check_out_time}")
        print(f"Check-ins Today: {self.check_ins_today}")
        print(f"Check-outs Today: {self.check_outs_today}")
        print("\n-- Amenities --")
        for item in self.amenities:
            print(f"- {item}")
        print("\n-- Room Status --")
        for room_no in sorted(self.rooms):
            info = self.rooms[room_no]
            guest = info["guest"] if info["guest"] else "-"
            print(f"Room {room_no}: {info['status'].capitalize():10} Guest: {guest}")
    def display_room(self, room_no):
        if room_no not in self.rooms:
            print(f"Room {room_no} does not exist. Please enter a number between 101 and 120.")
            return
        info = self.rooms[room_no]
        guest = info["guest"] if info["guest"] else "None"      

        print(f"\n===== Room {room_no} Details =====")
        print(f"Status: {info['status'].capitalize()}")
        print(f"Guest: {guest}")
        print(f"Check-in Time: {self.check_in_time}")
        print(f"Check-out Time: {self.check_out_time}")

if __name__ == "__main__":
    hotel = Hotel("XYZ Grand Hotel")

    print(f"===== Welcome to {hotel.name} =====")
    user_input = input("Enter a room number (101-120): ").strip()

    if user_input.isdigit():
        hotel.display_room(int(user_input))
    else:
        print("Invalid input. Please enter a numeric room number.")