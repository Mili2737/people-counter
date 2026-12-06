class LineCounter:
    """Line cross karne wale logon ko IN/OUT ginta hai."""

    def __init__(self, line_y, in_direction="down"):
        self.line_y = line_y
        self.in_direction = in_direction
        self.last_side = {}
        self.counted = set()
        self.count_in = 0
        self.count_out = 0

    def update(self, track_id, cy):
        side = 1 if cy > self.line_y else -1
        prev = self.last_side.get(track_id)
        self.last_side[track_id] = side

        if prev is None or prev == side or track_id in self.counted:
            return None

        self.counted.add(track_id)
        moved_down = prev == -1 and side == 1
        is_in = moved_down if self.in_direction == "down" else not moved_down

        if is_in:
            self.count_in += 1
            return "IN"
        self.count_out += 1
        return "OUT"

    @property
    def inside(self):
        return self.count_in - self.count_out