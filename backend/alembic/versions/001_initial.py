"""initial migration

Revision ID: 001
Revises:
Create Date: 2024-01-01 00:00:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision: str = '001'
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Create enum types
    op.execute("CREATE TYPE userrole AS ENUM ('user', 'moderator', 'admin')")
    op.execute("CREATE TYPE userlevel AS ENUM ('newcomer', 'survivor', 'veteran', 'crisis_master', 'legend')")
    op.execute("CREATE TYPE badgetype AS ENUM ('verified_developer', 'first_post', 'helpful_10', 'helpful_50', 'helpful_100', 'crisis_survivor', 'top_contributor')")
    op.execute("CREATE TYPE verificationtype AS ENUM ('email', 'company_email')")
    op.execute("CREATE TYPE writingmode AS ENUM ('ai_interview', 'free_writing', 'one_line', 'template')")
    op.execute("CREATE TYPE anonymitylevel AS ENUM ('level_1', 'level_2', 'level_3')")
    op.execute("CREATE TYPE poststatus AS ENUM ('draft', 'published', 'analyzing', 'archived')")
    op.execute("CREATE TYPE reactiontype AS ENUM ('helpful')")

    # Users table
    op.create_table('users',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('email', sa.String(255), nullable=False),
        sa.Column('hashed_password', sa.String(255), nullable=False),
        sa.Column('username', sa.String(100), nullable=False),
        sa.Column('role', postgresql.ENUM('user', 'moderator', 'admin', name='userrole', create_type=False), nullable=True),
        sa.Column('level', postgresql.ENUM('newcomer', 'survivor', 'veteran', 'crisis_master', 'legend', name='userlevel', create_type=False), nullable=True),
        sa.Column('karma_points', sa.Integer(), nullable=True, default=0),
        sa.Column('is_active', sa.Boolean(), nullable=True, default=True),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=True),
        sa.Column('updated_at', sa.DateTime(timezone=True), nullable=True),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_users_id'), 'users', ['id'], unique=False)
    op.create_index(op.f('ix_users_email'), 'users', ['email'], unique=True)
    op.create_index(op.f('ix_users_username'), 'users', ['username'], unique=True)

    # User verifications table
    op.create_table('user_verifications',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('user_id', sa.Integer(), nullable=False),
        sa.Column('type', postgresql.ENUM('email', 'company_email', name='verificationtype', create_type=False), nullable=False),
        sa.Column('verified_at', sa.DateTime(timezone=True), nullable=True),
        sa.Column('extra_data', sa.JSON(), nullable=True),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=True),
        sa.ForeignKeyConstraint(['user_id'], ['users.id'], ),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_user_verifications_id'), 'user_verifications', ['id'], unique=False)

    # User badges table
    op.create_table('user_badges',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('user_id', sa.Integer(), nullable=False),
        sa.Column('badge_type', postgresql.ENUM('verified_developer', 'first_post', 'helpful_10', 'helpful_50', 'helpful_100', 'crisis_survivor', 'top_contributor', name='badgetype', create_type=False), nullable=False),
        sa.Column('earned_at', sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=True),
        sa.Column('extra_data', sa.JSON(), nullable=True),
        sa.ForeignKeyConstraint(['user_id'], ['users.id'], ),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_user_badges_id'), 'user_badges', ['id'], unique=False)

    # Posts table
    op.create_table('posts',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('user_id', sa.Integer(), nullable=False),
        sa.Column('title', sa.String(500), nullable=False),
        sa.Column('content', sa.Text(), nullable=False),
        sa.Column('writing_mode', postgresql.ENUM('ai_interview', 'free_writing', 'one_line', 'template', name='writingmode', create_type=False), nullable=True),
        sa.Column('anonymity_level', postgresql.ENUM('level_1', 'level_2', 'level_3', name='anonymitylevel', create_type=False), nullable=True),
        sa.Column('status', postgresql.ENUM('draft', 'published', 'analyzing', 'archived', name='poststatus', create_type=False), nullable=True),
        sa.Column('view_count', sa.Integer(), nullable=True, default=0),
        sa.Column('helpful_count', sa.Integer(), nullable=True, default=0),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=True),
        sa.Column('updated_at', sa.DateTime(timezone=True), nullable=True),
        sa.ForeignKeyConstraint(['user_id'], ['users.id'], ),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_posts_id'), 'posts', ['id'], unique=False)

    # Post AI analysis table
    op.create_table('post_ai_analysis',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('post_id', sa.Integer(), nullable=False),
        sa.Column('company_size', sa.String(100), nullable=True),
        sa.Column('company_stage', sa.String(100), nullable=True),
        sa.Column('industry', sa.String(100), nullable=True),
        sa.Column('tech_stack', sa.JSON(), nullable=True),
        sa.Column('architecture', sa.String(200), nullable=True),
        sa.Column('crisis_types', sa.JSON(), nullable=True),
        sa.Column('root_cause', sa.Text(), nullable=True),
        sa.Column('decision_taken', sa.Text(), nullable=True),
        sa.Column('outcome', sa.String(100), nullable=True),
        sa.Column('lesson_summary', sa.Text(), nullable=True),
        sa.Column('confidence_score', sa.Integer(), nullable=True),
        sa.Column('analyzed_at', sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=True),
        sa.ForeignKeyConstraint(['post_id'], ['posts.id'], ),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('post_id')
    )
    op.create_index(op.f('ix_post_ai_analysis_id'), 'post_ai_analysis', ['id'], unique=False)

    # Post reactions table
    op.create_table('post_reactions',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('post_id', sa.Integer(), nullable=False),
        sa.Column('user_id', sa.Integer(), nullable=False),
        sa.Column('type', postgresql.ENUM('helpful', name='reactiontype', create_type=False), nullable=True),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=True),
        sa.ForeignKeyConstraint(['post_id'], ['posts.id'], ),
        sa.ForeignKeyConstraint(['user_id'], ['users.id'], ),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_post_reactions_id'), 'post_reactions', ['id'], unique=False)

    # Tags table
    op.create_table('tags',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('name', sa.String(100), nullable=False),
        sa.Column('category', sa.String(50), nullable=True),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=True),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('name')
    )
    op.create_index(op.f('ix_tags_id'), 'tags', ['id'], unique=False)

    # Post tags table
    op.create_table('post_tags',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('post_id', sa.Integer(), nullable=False),
        sa.Column('tag_id', sa.Integer(), nullable=False),
        sa.ForeignKeyConstraint(['post_id'], ['posts.id'], ),
        sa.ForeignKeyConstraint(['tag_id'], ['tags.id'], ),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_post_tags_id'), 'post_tags', ['id'], unique=False)

    # Case study cards table
    op.create_table('case_study_cards',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('post_id', sa.Integer(), nullable=False),
        sa.Column('unique_slug', sa.String(100), nullable=False),
        sa.Column('card_data', sa.JSON(), nullable=False),
        sa.Column('og_image_url', sa.String(500), nullable=True),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=True),
        sa.Column('updated_at', sa.DateTime(timezone=True), nullable=True),
        sa.ForeignKeyConstraint(['post_id'], ['posts.id'], ),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('post_id')
    )
    op.create_index(op.f('ix_case_study_cards_id'), 'case_study_cards', ['id'], unique=False)
    op.create_index(op.f('ix_case_study_cards_unique_slug'), 'case_study_cards', ['unique_slug'], unique=True)


def downgrade() -> None:
    op.drop_index(op.f('ix_case_study_cards_unique_slug'), table_name='case_study_cards')
    op.drop_index(op.f('ix_case_study_cards_id'), table_name='case_study_cards')
    op.drop_table('case_study_cards')
    op.drop_index(op.f('ix_post_tags_id'), table_name='post_tags')
    op.drop_table('post_tags')
    op.drop_index(op.f('ix_tags_id'), table_name='tags')
    op.drop_table('tags')
    op.drop_index(op.f('ix_post_reactions_id'), table_name='post_reactions')
    op.drop_table('post_reactions')
    op.drop_index(op.f('ix_post_ai_analysis_id'), table_name='post_ai_analysis')
    op.drop_table('post_ai_analysis')
    op.drop_index(op.f('ix_posts_id'), table_name='posts')
    op.drop_table('posts')
    op.drop_index(op.f('ix_user_badges_id'), table_name='user_badges')
    op.drop_table('user_badges')
    op.drop_index(op.f('ix_user_verifications_id'), table_name='user_verifications')
    op.drop_table('user_verifications')
    op.drop_index(op.f('ix_users_username'), table_name='users')
    op.drop_index(op.f('ix_users_email'), table_name='users')
    op.drop_index(op.f('ix_users_id'), table_name='users')
    op.drop_table('users')

    op.execute("DROP TYPE reactiontype")
    op.execute("DROP TYPE poststatus")
    op.execute("DROP TYPE anonymitylevel")
    op.execute("DROP TYPE writingmode")
    op.execute("DROP TYPE verificationtype")
    op.execute("DROP TYPE badgetype")
    op.execute("DROP TYPE userlevel")
    op.execute("DROP TYPE userrole")
