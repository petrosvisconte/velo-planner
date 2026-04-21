# A complete workout, either steady-state (no intervals) or interval-based.
# Intervals allow mixed structures (e.g., over-unders, VO2 progressions).
class Workout:
    def __init__(self, wtype, duration=None, intervals=None, steady_power=None, target_hr=None, hr_zone=None, rpe=None, notes=""):
        self.wtype = wtype
        self.duration = duration
        self.intervals = intervals or []
        self.steady_power = steady_power 
        self.target_hr = target_hr
        self.hr_zone = hr_zone
        self.rpe = rpe
        self.notes = notes

    def __repr__(self):
        if self.intervals:
            interval_str = ", ".join([repr(i) for i in self.intervals])
            return f"{self.wtype}: [{interval_str}], rpe = {self.rpe}, hr_zone = {self.hr_zone}"
        else:
            return f"{self.wtype}: [steady @ {self.steady_power}], rpe = {self.rpe}, hr_zone = {self.hr_zone}"


# Represents a single segment of work within a workout.
# Workouts may contain zero, one, or many intervals of varying lengths.
class Interval:
    def __init__(self, duration, power_target):
        self.duration = duration
        self.power_target = power_target

    def __repr__(self):
        return f"{self.duration} min @ {self.power_target}"

# Returns a hr_zone used for the initialization of a Workout object using a given workout type (wtype).
# Allows for hr_zone to not be required as a passed argument.  
def categorize_hr_zone(wtype):
    if wtype == "Zone 2":
        return "Z2"
    elif wtype == "Tempo":
        return "Z3"
    elif wtype == "Threshold":
        return "Z4"
    elif wtype == "VO2 Max":
        return "Z5"


# Creates a steady Zone 2 ride.
# Duration is the full workout length in minutes, with no intervals.
# Power target is set as 55–75% of FTP, matching aerobic endurance intensity.
def zone2_workout(ftp, duration, notes=""):
    return Workout(
        wtype="Zone 2",
        duration=duration,
        steady_power=f"{int(0.55*ftp)}–{int(0.75*ftp)} W",
        hr_zone=categorize_hr_zone("Zone 2"),
        rpe="4-5",
        notes=notes
    )

# Creates a VO2max interval workout using a template sufficient for most VO2max sessions. 
# Uses 115–120% of FTP for the work intervals.
def vo2_workout(ftp, intensity, reps=3, interval=3, rest=3, notes=""):
    power = f"{int((intensity-0.01)*ftp)}–{int((intensity+0.01)*ftp)} W"
    intervals = [Interval(interval, power) for _ in range(reps)]
    return Workout(
        wtype="VO2 Max",
        intervals=intervals,
        hr_zone="Z5",
        rpe="9",
        notes=notes
    )

# Creates a interval workout where intervals are varying in length or power. 
# Used for Threshold and VO2max workouts. 
def interval_workout(wtype, ftp, interval_specs, rpe=None, notes=""):
    intervals = []
    for duration, power in interval_specs:
        if isinstance(power, str):
            power_target = power
        else:
            power_target = f"{int(power * ftp)} W"
        intervals.append(Interval(duration, power_target))

    return Workout(
        wtype=wtype,
        intervals=intervals,
        hr_zone=categorize_hr_zone(wtype),
        rpe=rpe,
        notes=notes
    )