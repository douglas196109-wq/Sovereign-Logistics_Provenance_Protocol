import hashlib
import datetime

def create_custody_seal(shipment_id, current_gps, last_hash="0000"):
    # Target Route: Only "Green Zones" allowed
    # (In production, this cross-references Repo 1's land data)
    
    timestamp = str(datetime.datetime.now())
    data_to_seal = f"{shipment_id}{current_gps}{timestamp}{last_hash}"
    
    # Generate the Immutable Hash (The Sovereign Seal)
    new_seal = hashlib.sha256(data_to_seal.encode()).hexdigest()
    
    print(f"--- GENERATING CUSTODY SEAL ---")
    print(f"Shipment ID: {shipment_id}")
    print(f"Current GPS: {current_gps}")
    print(f"Sovereign Hash: {new_seal}")
    
    return new_seal

# Simulation: Verifying 'Green Steel' from Repo 3 as it leaves the factory
seal_1 = create_custody_seal("SHIP-STEEL-X99", "41.8781 N, 87.6298 W")
