from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision = '20250908_0001_init'
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.execute('CREATE EXTENSION IF NOT EXISTS "uuid-ossp";')

    op.create_table(
        'users',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True, server_default=sa.text('uuid_generate_v4()')),
        sa.Column('name', sa.String(120), nullable=False),
        sa.Column('email', sa.String(255), nullable=False, unique=True),
        sa.Column('password_hash', sa.String(255), nullable=False),
        sa.Column('phone', sa.String(30), nullable=True),
        sa.Column('role', sa.String(20), nullable=False, server_default='user'),
        sa.Column('created_at', sa.DateTime(timezone=True), nullable=False, server_default=sa.text('NOW()')),
    )

    op.create_table(
        'utensils',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True, server_default=sa.text('uuid_generate_v4()')),
        sa.Column('name', sa.String(120), nullable=False, unique=True),
        sa.Column('quantity', sa.Integer, nullable=False, server_default='0'),
        sa.Column('rental_rate', sa.Numeric(10,2), nullable=False, server_default='0'),
        sa.Column('condition', sa.String(50), nullable=False, server_default='good'),
        sa.Column('created_at', sa.DateTime(timezone=True), nullable=False, server_default=sa.text('NOW()')),
    )

    op.create_table(
        'bookings',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True, server_default=sa.text('uuid_generate_v4()')),
        sa.Column('user_id', postgresql.UUID(as_uuid=True), sa.ForeignKey('users.id', ondelete='CASCADE'), nullable=False),
        sa.Column('utensil_list', postgresql.JSONB, nullable=False),
        sa.Column('cost', sa.Numeric(10,2), nullable=False),
        sa.Column('deposit', sa.Numeric(10,2), nullable=False),
        sa.Column('tracking_number', sa.String(32), nullable=False, unique=True),
        sa.Column('status', sa.String(20), nullable=False, server_default='pending'),
        sa.Column('created_at', sa.DateTime(timezone=True), nullable=False, server_default=sa.text('NOW()')),
        sa.Column('updated_at', sa.DateTime(timezone=True), nullable=False, server_default=sa.text('NOW()')),
    )

    op.create_table(
        'payments',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True, server_default=sa.text('uuid_generate_v4()')),
        sa.Column('booking_id', postgresql.UUID(as_uuid=True), sa.ForeignKey('bookings.id', ondelete='CASCADE'), nullable=False),
        sa.Column('amount_paid', sa.Numeric(10,2), nullable=False),
        sa.Column('balance', sa.Numeric(10,2), nullable=False, server_default='0'),
        sa.Column('refund_status', sa.String(20), nullable=False, server_default='none'),
        sa.Column('created_at', sa.DateTime(timezone=True), nullable=False, server_default=sa.text('NOW()')),
    )

    op.create_table(
        'forecast_data',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True, server_default=sa.text('uuid_generate_v4()')),
        sa.Column('utensil_id', postgresql.UUID(as_uuid=True), sa.ForeignKey('utensils.id', ondelete='CASCADE'), nullable=False),
        sa.Column('date', sa.Date, nullable=False),
        sa.Column('predicted_demand', sa.Integer, nullable=False),
        sa.Column('actual_demand', sa.Integer, nullable=True),
        sa.UniqueConstraint('utensil_id', 'date', name='ux_forecast_utensil_date'),
    )


def downgrade() -> None:
    op.drop_table('forecast_data')
    op.drop_table('payments')
    op.drop_table('bookings')
    op.drop_table('utensils')
    op.drop_table('users')

