from django.db import models
from datetime import datetime


class Marriage(models.Model):
    krama_number = models.CharField(max_length=25, blank=True, null=True,unique=True, editable=False)
    # Groom fields
    groom_parish = models.CharField(max_length=100, blank=True, null=True)
    groom_parish_name = models.CharField(max_length=100, blank=True, null=True)
    groom_unit = models.CharField(max_length=100, blank=True, null=True)
    groom_house_name = models.CharField(max_length=100, blank=True, null=True)
    groom_name = models.CharField(max_length=100, blank=True, null=True)
    groom_father_name = models.CharField(max_length=100, blank=True, null=True)
    groom_mother_name = models.CharField(max_length=100, blank=True, null=True)
    groom_date_of_birth = models.DateField(blank=True, null=True)
    groom_baptism_date = models.DateField(blank=True, null=True)

    # Bride fields
    bride_parish = models.CharField(max_length=100, blank=True, null=True)
    bride_parish_name = models.CharField(max_length=100, blank=True, null=True)
    bride_unit = models.CharField(max_length=100, blank=True, null=True)
    bride_house_name = models.CharField(max_length=100, blank=True, null=True)
    bride_name = models.CharField(max_length=100, blank=True, null=True)
    bride_father_name = models.CharField(max_length=100, blank=True, null=True)
    bride_mother_name = models.CharField(max_length=100, blank=True, null=True)
    bride_date_of_birth = models.DateField(blank=True, null=True)
    bride_baptism_date = models.DateField(blank=True, null=True)

    # Witnesses and Marriage Details
    first_witness_name = models.CharField(max_length=100, blank=True, null=True)
    first_witness_house = models.CharField(max_length=100, blank=True, null=True)
    first_witness_parish = models.CharField(max_length=100, blank=True, null=True)
    second_witness_name = models.CharField(max_length=100, blank=True, null=True)
    second_witness_house = models.CharField(max_length=100, blank=True, null=True)
    second_witness_parish = models.CharField(max_length=100, blank=True, null=True)
    marriage_date = models.DateField(blank=True, null=True)
    marriage_place = models.CharField(max_length=100, blank=True, null=True)
    vaidh_name = models.CharField(max_length=100, blank=True, null=True)
    remark = models.TextField(blank=True, null=True)

    # Verification Email
    email = models.EmailField(blank=True, null=True)

    
    @classmethod
    def generate_krama_number(cls):
        year = datetime.now().year
        last_number = 0
        new_krama_number = f"{last_number + 1}/{year}"
        
        # Check if the generated krama_number already exists
        while cls.objects.filter(krama_number=new_krama_number).exists():
            # If exists, increment the number and try again
            last_number += 1
            new_krama_number = f"{last_number + 1}/{year}"
        
        return new_krama_number

    def save(self, *args, **kwargs):
        if not self.krama_number:  # Only set if not already set
            self.krama_number = self.generate_krama_number()
        super().save(*args, **kwargs)  # Save the instance with the generated krama_number

    def __str__(self):
        return f"Marriage: {self.groom_name} & {self.bride_name} on {self.marriage_date}"

    class Meta:
        verbose_name_plural = "Marriages Details"



class SignOfConsent(models.Model):
    place = models.CharField(max_length=255)
    date = models.DateTimeField()
    church_name = models.CharField(max_length=255)
    father_name = models.CharField(max_length=255)
    bride_or_groom_name = models.CharField(max_length=255)
    house_name = models.CharField(max_length=255)
    baptism_name = models.CharField(max_length=255)
    father_parent_name = models.CharField(max_length=255)
    mother_parent_name = models.CharField(max_length=255)
    date_of_birth = models.DateField()
    baptism_date_place = models.CharField(max_length=255)
    date_of_proposed_consent = models.DateField()
    vacancy_permission = models.TextField()

    def __str__(self):
        return f"{self.bride_or_groom_name} - {self.date}"
    

    class Meta:
        verbose_name_plural = "Sign of Consent"


class MarriageAdvertisement(models.Model):
    place = models.CharField(max_length=255)
    date = models.DateTimeField()
    church_name = models.CharField(max_length=255)
    father_name = models.CharField(max_length=255)
    bride_or_groom_name = models.CharField(max_length=255)
    house_name = models.CharField(max_length=255)
    baptism_name = models.CharField(max_length=255)
    father_parent_name = models.CharField(max_length=255)
    mother_parent_name = models.CharField(max_length=255)
    date_of_birth = models.DateField()
    baptism_date_place = models.CharField(max_length=255)
    date_of_proposed_consent = models.DateField()
    vacancy_permission = models.TextField()

    def __str__(self):
        return f"{self.bride_or_groom_name} - {self.date}"
    

    class Meta:
        verbose_name_plural = "Marriage advertisement"


class KettuKuri(models.Model):
    place = models.CharField(max_length=255)
    date = models.DateTimeField()
    church_name = models.CharField(max_length=255)
    father_name = models.CharField(max_length=255)
    bride_or_groom_name = models.CharField(max_length=255)
    house_name = models.CharField(max_length=255)
    baptism_name = models.CharField(max_length=255)
    father_parent_name = models.CharField(max_length=255)
    mother_parent_name = models.CharField(max_length=255)
    date_of_birth = models.DateField()
    baptism_date_place = models.CharField(max_length=255)
    date_of_proposed_consent = models.DateField()
    vacancy_permission = models.TextField()

    def __str__(self):
        return f"{self.bride_or_groom_name} - {self.date}"
    

    class Meta:
        verbose_name_plural = "ദേശകുറി / കെട്ടുകുറി"




class Applied_Certificate(models.Model):
    pass

