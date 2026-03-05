from django.db import models


class Unit(models.Model):
    unit_name = models.CharField(max_length=50)

    def __str__(self):
        return self.unit_name
    
class House(models.Model):
    unit = models.ForeignKey(Unit, on_delete=models.CASCADE, related_name="houses")
    house_name = models.CharField(max_length=50)
    father_name = models.CharField(max_length=100)
    age = models.IntegerField()
    gender = models.CharField(max_length=10,default="Male",editable=False,)
    contact_number = models.CharField(max_length=15, blank=True, null=True)
    
    # Always default to "Father"
    member_type = models.CharField(
        max_length=20,
        default="Father",
        editable=False,  # This makes the field non-editable in forms
    )
    
    # Important dates
    date_of_birth = models.DateField()
    date_of_baptism = models.DateField()
    stability_date = models.DateField(blank=True, null=True)  # Optional
    wedding_date = models.DateField(blank=True, null=True)   # Optional

    mother_name = models.CharField(max_length=100,blank=True, null=True)
    mother_age = models.IntegerField(blank=True, null=True)
    mother_gender = models.CharField(max_length=10, default="Female",editable=False)
    mother_contact_number = models.CharField(max_length=15, blank=True, null=True)
    
    # Type of member (father, mother, etc.)
    mother_type = models.CharField(
        max_length=20,
        default="Mother",
        editable=False,  # This makes the field non-editable in forms
        )
    
    # Important dates
    mother_date_of_birth = models.DateField(blank=True, null=True)
    mother_date_of_baptism = models.DateField(blank=True, null=True)
    mother_stability_date = models.DateField(blank=True, null=True)  # Optional
    mother_wedding_date = models.DateField(blank=True, null=True)   # Optional


    def __str__(self):
        return f"{self.house_name} - {self.father_name}"
    
    class Meta:
        verbose_name_plural = "House"

class HouseMember(models.Model):
    # Reference to the House UNIT
    unit = models.ForeignKey(Unit, on_delete=models.CASCADE, related_name="members")

    # Reference to the House model
    house = models.ForeignKey(House, on_delete=models.CASCADE, related_name="members")
    
    # Member details
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    gender = models.CharField(max_length=10, choices=[("Male", "Male"), ("Female", "Female")])
    contact_number = models.CharField(max_length=15, blank=True, null=True)
    
    # Type of member (father, mother, etc.)
    type = models.CharField(
        max_length=20,
        choices=[
            ("Son", "Son"),
            ("Daughter", "Daughter"),
        ],
    )
    # Important dates
    date_of_birth = models.DateField()
    date_of_baptism = models.DateField()
    stability_date = models.DateField(blank=True, null=True)  # Optional
    wedding_date = models.DateField(blank=True, null=True)   # Optional

    def __str__(self):
        return f"{self.name} ({self.type}) in {self.house.house_name}"

    class Meta:
        verbose_name_plural = "House Members"


class nephew(models.Model):
    # Father's details
    father_unit = models.ForeignKey(
        Unit, on_delete=models.CASCADE, related_name="father_inlaws", verbose_name="Father's Unit"
    )
    father_house = models.ForeignKey(
        House, on_delete=models.CASCADE, related_name="father_inlaws", verbose_name="Father's House"
    )
    fathers_father = models.ForeignKey(
        House, on_delete=models.SET_NULL, null=True, blank=True, related_name="grandfather_father_inlaws", verbose_name="Father's Father"
    )
    fathers_mother = models.ForeignKey(
        House, on_delete=models.SET_NULL, null=True, blank=True, related_name="grandmother_father_inlaws", verbose_name="Father's Mother"
    )
    father = models.ForeignKey(
        HouseMember, on_delete=models.SET_NULL, null=True, blank=True, related_name="father_inlaws", verbose_name="Father"
    )

    # Mother's details
    mother_unit = models.ForeignKey(
        Unit, on_delete=models.CASCADE, related_name="mother_inlaws", verbose_name="Mother's Unit"
    )
    mother_house = models.ForeignKey(
        House, on_delete=models.CASCADE, related_name="mother_inlaws", verbose_name="Mother's House"
    )
    mothers_father = models.ForeignKey(
        House, on_delete=models.SET_NULL, null=True, blank=True, related_name="grandfather_mother_inlaws", verbose_name="Mother's Father"
    )
    mothers_mother = models.ForeignKey(
        House, on_delete=models.SET_NULL, null=True, blank=True, related_name="grandmother_mother_inlaws", verbose_name="Mother's Mother"
    )
    mother = models.ForeignKey(
        HouseMember, on_delete=models.SET_NULL, null=True, blank=True, related_name="mother_inlaws", verbose_name="Mother"
    )

    # Member details
    name = models.CharField(max_length=100)
    age = models.IntegerField()

    # Changed type to Son or Daughter
    type = models.CharField(
        max_length=20,
        choices=[("Son", "Son"), ("Daughter", "Daughter")],
        blank=True, null=True
    )
    gender = models.CharField(
        max_length=10, choices=[("Male", "Male"), ("Female", "Female")]
    )
    date_of_birth = models.DateField()
    date_of_baptism = models.DateField(blank=True, null=True)
    stability_date = models.DateField(blank=True, null=True)  # Optional

    def __str__(self):
        return f"{self.name} ({self.gender}) - In-law of {self.father_house.house_name}-{self.father_house.father_name}"

    class Meta:
        verbose_name_plural = "In-Laws"

