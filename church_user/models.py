from django.db import models
import os
from django.conf import settings
from django.core.files.storage import default_storage
from PIL import Image
from io import BytesIO
from django.core.files.base import ContentFile
from django.utils import timezone


class announcements(models.Model):
    title = models.CharField(max_length=50)
    description = models.CharField(max_length=200)
    time = models.DateTimeField()

    def __str__(self):
        return self.title

    class Meta:
            verbose_name_plural = "Annoncements"

class form_announcements(models.Model):
    title = models.CharField(max_length=50)
    description = models.CharField(max_length=200)
    time = models.DateTimeField()

    def __str__(self):
        return self.title

    class Meta:
            verbose_name_plural = "Form Announcements"

            
class gallery(models.Model):
    title = models.CharField(max_length=50)
    img = models.ImageField(upload_to='uploads/gallery')


    def __str__(self):
        return self.title

    class Meta:
            verbose_name_plural = "Gallery"

    def save(self, *args, **kwargs):
        # Check if an image is provided
        if self.img:
            # Open the image
            img = Image.open(self.img)  # Corrected: Use self.img, not self.image

            # Convert the image to RGB (important for non-JPEG formats like PNG)
            img = img.convert("RGB")

            # Compress the image by saving it in the desired quality
            output_io = BytesIO()
            img.save(output_io, format='JPEG', quality=80, optimize=True)  # Adjust quality (0-100)

            # Save the compressed image back to the model field
            output_io.seek(0)
            self.img.save(self.img.name, ContentFile(output_io.read()), save=False)  # Corrected: Use self.img, not self.image

        # Call the parent class's save method
        super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        if self.img:
            if default_storage.exists(self.img.name):
                default_storage.delete(self.img.name)        
        super().delete(*args, **kwargs)

class Donation(models.Model):
    title = models.CharField(max_length=50)
    description = models.CharField(max_length=200)
    amount = models.IntegerField()

    def __str__(self):
        return f"Donation by {self.title}"
    
    class Meta:
        verbose_name_plural = "Donations"


class Nercha(models.Model):
    title = models.CharField(max_length=50)
    description = models.TextField()
    amount = models.IntegerField()

    def __str__(self):
        return f"Nercha by {self.title}"

    class Meta:
        verbose_name_plural = "Nercha"


class NerchaTrans(models.Model):
    nercha = models.ForeignKey(Nercha, on_delete=models.CASCADE, related_name='transactions')
    name = models.CharField(max_length=100)
    razorpay_payment_id = models.CharField(max_length=15, null=True, blank=True)
    razorpay_order_id = models.CharField(max_length=15, null=True, blank=True)
    donor_email = models.EmailField(null=True, blank=True)
    donor_phone = models.CharField(max_length=15, null=True, blank=True)
    amount = models.IntegerField(blank=True, null=True)
    date = models.DateTimeField(default=timezone.now)
    payment_status = models.CharField(
        max_length=20,
        choices=[
            ('Pending', 'Pending'),
            ('Completed', 'Completed'),
            ('Failed', 'Failed')
        ],
        default='Pending'
    )

    def __str__(self):
        return f"Nercha by {self.name} for {self.nercha.title}"

    class Meta:
        verbose_name_plural = "Nercha Transactions"

class donation_trans(models.Model):
    donation = models.ForeignKey(Donation, on_delete=models.CASCADE)
    donor_name = models.CharField(max_length=100)
    razorpay_payment_id = models.CharField(max_length=15, null=True, blank=True)
    razorpay_order_id = models.CharField(max_length=15, null=True, blank=True)
    donor_email = models.EmailField(null=True, blank=True)  # Optional email field
    donor_phone = models.CharField(max_length=15, null=True, blank=True)  # Optional phone field
    amount = models.IntegerField(blank=True,null=True)
    date = models.DateTimeField(default=timezone.now)
    payment_status = models.CharField(max_length=20, choices=[('Pending', 'Pending'), ('Completed', 'Completed'), ('Failed', 'Failed')], default='Pending')

    def __str__(self):
        return f"Donation by {self.donor_name}"

    class Meta:
        verbose_name_plural = "Donations Transactions"


