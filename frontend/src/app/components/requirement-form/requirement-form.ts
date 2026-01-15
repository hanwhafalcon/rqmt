import { Component, Inject, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormBuilder, FormGroup, Validators, ReactiveFormsModule } from '@angular/forms';
import { MatDialogRef, MAT_DIALOG_DATA, MatDialogModule } from '@angular/material/dialog';
import { MatFormFieldModule } from '@angular/material/form-field';
import { MatInputModule } from '@angular/material/input';
import { MatButtonModule } from '@angular/material/button';
import { MatSelectModule } from '@angular/material/select';
import { MatIconModule } from '@angular/material/icon';
import { MatChipsModule } from '@angular/material/chips';
import { Api } from '../../services/api';
import { Requirement, RequirementCreate, RequirementUpdate, RequirementAnalysis } from '../../models/requirement.interface';

@Component({
  selector: 'app-requirement-form',
  standalone: true,
  imports: [
    CommonModule,
    ReactiveFormsModule,
    MatDialogModule,
    MatFormFieldModule,
    MatInputModule,
    MatButtonModule,
    MatSelectModule,
    MatIconModule,
    MatChipsModule
  ],
  templateUrl: './requirement-form.html',
  styleUrl: './requirement-form.scss',
})
export class RequirementForm implements OnInit {
  form: FormGroup;
  isEditMode = false;
  analysis: RequirementAnalysis | null = null;
  analyzing = false;

  constructor(
    private fb: FormBuilder,
    private api: Api,
    public dialogRef: MatDialogRef<RequirementForm>,
    @Inject(MAT_DIALOG_DATA) public data: { requirement?: Requirement; folderId?: number }
  ) {
    this.form = this.fb.group({
      title: ['', Validators.required],
      description: ['', Validators.required],
      priority: ['medium'],
      status: ['draft'],
      folder_id: [data.folderId || null]
    });

    this.isEditMode = !!data.requirement;
  }

  ngOnInit(): void {
    if (this.data.requirement) {
      this.form.patchValue({
        title: this.data.requirement.title,
        description: this.data.requirement.description,
        priority: this.data.requirement.priority,
        status: this.data.requirement.status,
        folder_id: this.data.requirement.folder_id
      });
    }
  }

  async analyzeDescription(): Promise<void> {
    const description = this.form.get('description')?.value;
    if (!description) return;

    this.analyzing = true;
    this.api.analyzeRequirement(description).subscribe({
      next: (analysis) => {
        this.analysis = analysis;
        this.analyzing = false;
      },
      error: () => {
        this.analyzing = false;
      }
    });
  }

  onSave(): void {
    if (this.form.invalid) return;

    const formValue = this.form.value;

    if (this.isEditMode && this.data.requirement) {
      const update: RequirementUpdate = formValue;
      this.api.updateRequirement(this.data.requirement.id, update).subscribe({
        next: () => this.dialogRef.close(true),
        error: (err) => console.error(err)
      });
    } else {
      const create: RequirementCreate = formValue;
      this.api.createRequirement(create).subscribe({
        next: () => this.dialogRef.close(true),
        error: (err) => console.error(err)
      });
    }
  }

  onCancel(): void {
    this.dialogRef.close();
  }
}
