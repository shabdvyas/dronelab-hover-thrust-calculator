"""Hover thrust and power calculations via momentum theory."""
import math
G=9.80665; RHO=1.225

def hover(mass_kg, motors, prop_diameter_m, max_thrust_n_per_motor, fom=0.70, voltage=16.8):
    weight=mass_kg*G; per_motor=weight/motors
    twr=(max_thrust_n_per_motor*motors)/weight
    area=motors*math.pi*(prop_diameter_m/2)**2
    v_induced=math.sqrt(weight/(2*RHO*area))
    ideal_power=weight*v_induced; real_power=ideal_power/fom
    return dict(weight=weight, per_motor=per_motor, twr=twr,
                throttle=100/twr, v_i=v_induced, power=real_power,
                current=real_power/voltage)

def main():
    print("DroneLab Hover Thrust Calculator"); print("="*60)
    for name,mass,motors,prop,max_t in [
        ("5-inch quad",0.65,4,0.127,9.5),("Camera quad",1.45,4,0.254,18),
        ("Hex mapper",3.2,6,0.381,32),("Heavy octo",8.5,8,0.533,55)]:
        r=hover(mass,motors,prop,max_t)
        verdict="healthy" if 1.8<=r["twr"]<=3.5 else "check sizing"
        print(f"{name:<14} {mass:4.2f} kg | {r['per_motor']:5.2f} N/motor | T:W {r['twr']:.2f}:1 "
              f"| hover ~{r['throttle']:.0f}% | {r['power']:.0f} W | {r['current']:.1f} A | {verdict}")
    print("\nPayload sweep (camera quad, 1.45 kg base):")
    for extra in (0,0.25,0.5,0.75):
        r=hover(1.45+extra,4,0.254,18)
        print(f"  +{extra:.2f} kg -> T:W {r['twr']:.2f}:1, hover {r['throttle']:.0f}%, {r['power']:.0f} W")

if __name__ == "__main__":
    main()
