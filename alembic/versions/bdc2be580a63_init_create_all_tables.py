"""init: create all tables

Revision ID: bdc2be580a63
Revises: 
Create Date: 2026-05-11 04:27:49.547945

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'bdc2be580a63'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Create all tables"""

    # ================== users ==================
    op.create_table('users',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('email', sa.String(), nullable=False),
        sa.Column('telegram_id', sa.BigInteger(), nullable=False),
        sa.Column('username', sa.String(), nullable=True),
        sa.Column('created_at', sa.DateTime(), server_default=sa.text('now()'), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=True),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('email'),
        sa.UniqueConstraint('telegram_id')
    )
    op.create_index(op.f('ix_users_email'), 'users', ['email'], unique=True)
    op.create_index(op.f('ix_users_telegram_id'), 'users', ['telegram_id'], unique=True)

    # ================== pets ==================
    op.create_table('pets',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('owner_id', sa.Integer(), nullable=False),
        sa.Column('name', sa.String(), nullable=False),
        sa.Column('species', sa.String(), nullable=False),
        sa.Column('breed', sa.String(), nullable=True),
        sa.Column('date_of_birth', sa.Date(), nullable=True),
        sa.Column('gender', sa.Enum('MALE', 'FEMALE', name='gender_type'), nullable=False),
        sa.Column('color', sa.String(), nullable=True),
        sa.Column('microchip_number', sa.String(), nullable=True),
        sa.Column('photo_url', sa.String(), nullable=True),
        sa.ForeignKeyConstraint(['owner_id'], ['users.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id')
    )

    # ================== feeding_plans ==================
    op.create_table('feeding_plans',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('pet_id', sa.Integer(), nullable=False),
        sa.Column('feed_brand', sa.String(), nullable=False),
        sa.Column('feed_name', sa.String(), nullable=False),
        sa.Column('daily_norm_grams', sa.Integer(), nullable=False),
        sa.Column('package_size_grams', sa.Integer(), nullable=False),
        sa.Column('current_stock_grams', sa.Integer(), server_default='0', nullable=False),
        sa.Column('days_left', sa.Integer(), nullable=True),
        sa.Column('next_purchase_date', sa.Date(), nullable=True),
        sa.Column('last_updated', sa.DateTime(), server_default=sa.text('now()'), nullable=False),
        sa.ForeignKeyConstraint(['pet_id'], ['pets.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('pet_id')
    )

    # ================== reminders ==================
    op.create_table('reminders',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('pet_id', sa.Integer(), nullable=False),
        sa.Column('title', sa.String(), nullable=False),
        sa.Column('reminder_type', sa.Enum(
            'VACCINATION',
            'DEWORMING',
            'GROOMING',
            'VET_VISIT',
            'FEEDING_PURCHASE',
            'WEIGHT_CHECK',
            'SHOPPING',
            'DAILY_CARE',
            'OTHER',
            name='reminder_type'
        ),
                  nullable=False
                  ),
        sa.Column('scheduled_date', sa.Date(), nullable=False),
        sa.Column('repeat_every_days', sa.Integer(), nullable=True),
        sa.Column('is_active', sa.Boolean(), server_default='true', nullable=False),
        sa.Column('completed_at', sa.DateTime(), nullable=True),
        sa.Column('source_id', sa.Integer(), nullable=True),
        sa.Column('source_type', sa.String(), nullable=True),
        sa.ForeignKeyConstraint(['pet_id'], ['pets.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id')
    )

    # ================== vaccinations ==================
    op.create_table('vaccinations',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('pet_id', sa.Integer(), nullable=False),
        sa.Column('vaccine_name', sa.String(), nullable=False),
        sa.Column('date_given', sa.Date(), nullable=False),
        sa.Column('next_date', sa.Date(), nullable=True),
        sa.Column('batch_number', sa.String(), nullable=True),
        sa.Column('vet_clinic', sa.String(), nullable=True),
        sa.Column('notes', sa.Text(), nullable=True),
        sa.Column('document_url', sa.String(), nullable=True),
        sa.ForeignKeyConstraint(['pet_id'], ['pets.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id')
    )

    # ================== health_records ==================
    op.create_table('health_records',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('pet_id', sa.Integer(), nullable=False),
        sa.Column('record_type', sa.Enum(
            'TREATMENT',
            'GROOMING',
            'VISIT',
            'ILLNESS',
            'INJURY',
            'SURGERY',
            name='record_type'
        ),
                  nullable=False),
        sa.Column('title', sa.String(), nullable=False),
        sa.Column('description', sa.Text(), nullable=True),
        sa.Column('visit_date', sa.Date(), nullable=False),
        sa.Column('vet_name', sa.String(), nullable=True),
        sa.Column('cost', sa.Numeric(precision=10, scale=2), nullable=True),
        sa.Column('document_url', sa.String(), nullable=True),
        sa.ForeignKeyConstraint(['pet_id'], ['pets.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id')
    )

    # ================== weight_logs ==================
    op.create_table('weight_logs',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('pet_id', sa.Integer(), nullable=False),
        sa.Column('weight', sa.Float(), nullable=False),
        sa.Column('logged_at', sa.Date(), server_default=sa.text('CURRENT_DATE'), nullable=False),
        sa.Column('created_at', sa.DateTime(), server_default=sa.text('now()'), nullable=False),
        sa.ForeignKeyConstraint(['pet_id'], ['pets.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id')
    )

    # ================== events ==================
    op.create_table('events',
                    sa.Column('id', sa.Integer(), nullable=False),
                    sa.Column('pet_id', sa.Integer(), nullable=False),
                    sa.Column('title', sa.String(), nullable=False),
                    sa.Column('event_type', sa.Enum(
                        'VACCINATION',
                        'DEWORMING',
                        'GROOMING',
                        'VET_VISIT',
                        'FEEDING_PURCHASE',
                        'WEIGHT_CHECK',
                        'SHOPPING',
                        'DAILY_CARE',
                        'OTHER',
                        name='reminder_type'
                    ),
                              nullable=False
                              ),
                    sa.Column('event_date', sa.Date(), nullable=False),
                    sa.Column('description', sa.Text(), nullable=True),
                    sa.Column('cost', sa.Numeric(precision=10, scale=2), nullable=True),
                    sa.Column('document_url', sa.String(), nullable=True),
                    sa.Column('notes', sa.Text(), nullable=True),
                    sa.Column('reminder_id', sa.Integer(), nullable=True),
                    sa.Column('vaccination_id', sa.Integer(), nullable=True),
                    sa.Column('health_record_id', sa.Integer(), nullable=True),
                    sa.ForeignKeyConstraint(['pet_id'], ['pets.id'], ondelete='CASCADE'),
                    sa.ForeignKeyConstraint(['reminder_id'], ['reminders.id'], ondelete='SET NULL'),
                    sa.ForeignKeyConstraint(['vaccination_id'], ['vaccinations.id'], ondelete='SET NULL'),
                    sa.ForeignKeyConstraint(['health_record_id'], ['health_records.id'], ondelete='SET NULL'),
                    sa.PrimaryKeyConstraint('id')
                    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table('events')
    op.drop_table('weight_logs')
    op.drop_table('health_records')
    op.drop_table('vaccinations')
    op.drop_table('reminders')
    op.drop_table('feeding_plans')
    op.drop_table('pets')
    op.drop_table('users')
