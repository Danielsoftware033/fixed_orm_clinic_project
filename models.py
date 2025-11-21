from sqlalchemy import DateTime, create_engine, Column, Integer, String, Date, ForeignKey, Boolean, Text
from sqlalchemy.orm import sessionmaker, relationship, declarative_base, Mapped, mapped_column
from datetime import date, datetime 

# Database setup
Base = declarative_base()
engine = create_engine('sqlite:///pet_clinic.db')
Session = sessionmaker(bind=engine)
session = Session()


class Owners(Base):
    """Owners model representing pet owners"""
    __tablename__ = 'owners'
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    phone: Mapped[str] = mapped_column(String(20), nullable=False)
    email: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    password: Mapped[str] = mapped_column(String(100), nullable=False)
    
    # Relationship to pets (one-to-many)
    pets: Mapped[list["Pets"]] = relationship("Pets", back_populates="owner")
    
    def display(self):
        print("-----My Info-----")
        print("Name: ", self.name)
        print("Email ", self.email)
        print("Password: ", self.password)
        print("Phone: ", self.phone)



class Pets(Base):
    """Pets model representing pets in the clinic"""
    __tablename__ = 'pets'
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    species: Mapped[str] = mapped_column(String(50), nullable=False)  # e.g., "Dog", "Cat", "Bird"
    breed: Mapped[str] = mapped_column(String(100), nullable=True)
    age: Mapped[int] = mapped_column(Integer, nullable=True)
    owner_id: Mapped[int] = mapped_column(Integer, ForeignKey('owners.id'), nullable=False)
    
    # Relationships
    owner: Mapped["Owners"] = relationship("Owners", back_populates="pets")
    appointments: Mapped[list["Appointments"]] = relationship("Appointments", back_populates="pet")
    
    def display(self):
        print(self.name)
        print(self.species)
        print(self.breed)
        print(self.age)


class Vets(Base):
    """Veterinarian model representing clinic veterinarians"""
    __tablename__ = 'vets'
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    specialization: Mapped[str] = mapped_column(String(100), nullable=True)  # e.g., "General", "Surgery", "Dermatology"
    email: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    
    # Relationships
    appointments: Mapped[list["Appointments"]] = relationship("Appointments", back_populates="vet")

    def display(self):
        print(self.name)
        print(self.specialization)
        print(self.email)   
    


class Appointments(Base):
    """Appointments model representing pet appointments with veterinarians"""
    __tablename__ = 'appointments'
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    pet_id: Mapped[int] = mapped_column(Integer, ForeignKey('pets.id'), nullable=False)
    veterinarian_id: Mapped[int] = mapped_column(Integer, ForeignKey('vets.id'), nullable=False)
    appointment_date: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    notes: Mapped[str] = mapped_column(Text, nullable=True)
    status: Mapped[str] = mapped_column(String(20), default="Scheduled", nullable=False)  # "Scheduled", "Completed", "Cancelled"
    
    # Relationships
    pet: Mapped["Pets"] = relationship("Pets", back_populates="appointments")
    vet: Mapped["Vets"] = relationship("Vets", back_populates="appointments")
    
    def display(self):
        print("Appointment Id: ", self.id)
        print("Date: ", self.appointment_date)
        print("Vet: ", self.vet.display())
        print("Notes: ", self.notes)
        print("Status: ", self.status)

Base.metadata.create_all(bind=engine)

    
owner1 = Owners(name="Daniel Ocampo", phone="813-502-3412", email="dannytravels033@gmail.com", password="daniel12345")
owner2 = Owners(name="Ana Arcila", phone="201-407-1905", email="anaarcila1@hotmail.com", password="ana89222")
owner3 = Owners(name="Olga Sierra", phone="813-279-4130", email="olgasierra2751@yahoo.com", password="olga25222")

pet1 = Pets(name="Kosita", species="Dog", breed="Pekinese", age=6, owner=owner1)
pet2 = Pets(name="Snowy", species="Dog", breed="French Poodle", age=18, owner=owner2)
pet3 = Pets(name="Ringo", species="Dog", breed="Weiner", age=18, owner=owner2)
pet4 = Pets(name="Oscar", species="Dog", breed="Mixed Poodle", age=3, owner=owner1)
pet5 = Pets(name="Lexus", species="Cat", breed="feline", age=9, owner=owner3)
pet6 = Pets(name="Hennessy", species="Cat", breed="feline", age=10, owner=owner3)

vet1= Vets(name="Dr.Sarah Pontiac", specialization="General", email="sarahpontiac33@yahoo.com")
vet2= Vets(name="Dr.Tom Espinoza", specialization="Surgery", email="topdogsurgeon2@outlook.com")

appt1 = Appointments(pet=pet1, vet=vet1, appointment_date=datetime(2025,5,15,12,20) , notes="Regular check-up", status="Completed")
appt2 = Appointments(pet=pet2, vet=vet2, appointment_date=datetime(2025,5,20,9,20) , notes="Leg surgery", status="Scheduled")
appt3 = Appointments(pet=pet3, vet=vet1, appointment_date=datetime(2025,5,26,17,20) , notes="Food poisoning", status="Scheduled")
appt4 = Appointments(pet=pet1, vet=vet2, appointment_date=datetime(2025,6,1,11,50) , notes="Obstructed bowels", status="Scheduled")

session.add_all([
    owner1, owner2, owner3,
    pet1, pet2, pet3, pet4, pet5, pet6,
    vet1, vet2,
    appt1, appt2, appt3, appt4
])
    
session.commit()