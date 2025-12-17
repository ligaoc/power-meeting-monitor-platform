-- 创建 supabase_admin 角色 (supabase/postgres 镜像需要)
DO $$
BEGIN
    IF NOT EXISTS (SELECT FROM pg_roles WHERE rolname = 'supabase_admin') THEN
        CREATE ROLE supabase_admin SUPERUSER CREATEDB CREATEROLE LOGIN PASSWORD 'postgres123';
    END IF;
END
$$;

-- 启用UUID扩展
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- 创建 Supabase 兼容的角色
DO $$
BEGIN
    IF NOT EXISTS (SELECT FROM pg_roles WHERE rolname = 'anon') THEN
        CREATE ROLE anon NOLOGIN NOINHERIT;
    END IF;
    IF NOT EXISTS (SELECT FROM pg_roles WHERE rolname = 'authenticated') THEN
        CREATE ROLE authenticated NOLOGIN NOINHERIT;
    END IF;
    IF NOT EXISTS (SELECT FROM pg_roles WHERE rolname = 'service_role') THEN
        CREATE ROLE service_role NOLOGIN NOINHERIT BYPASSRLS;
    END IF;
    IF NOT EXISTS (SELECT FROM pg_roles WHERE rolname = 'authenticator') THEN
        CREATE ROLE authenticator NOINHERIT LOGIN PASSWORD 'postgres123';
    END IF;
END
$$;

-- 授予 authenticator 角色切换权限
GRANT anon TO authenticator;
GRANT authenticated TO authenticator;
GRANT service_role TO authenticator;

-- 授予角色权限
GRANT USAGE ON SCHEMA public TO anon, authenticated, service_role;

-- 用户表
CREATE TABLE IF NOT EXISTS users (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    username VARCHAR(100) NOT NULL,
    is_active BOOLEAN DEFAULT true,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    last_login TIMESTAMP WITH TIME ZONE
);

-- 角色表
CREATE TABLE IF NOT EXISTS roles (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name VARCHAR(100) NOT NULL,
    code VARCHAR(50) UNIQUE NOT NULL,
    description TEXT,
    is_active BOOLEAN DEFAULT true,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- 用户角色关联表
CREATE TABLE IF NOT EXISTS user_roles (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID REFERENCES users(id) ON DELETE CASCADE,
    role_id UUID REFERENCES roles(id) ON DELETE CASCADE,
    UNIQUE(user_id, role_id)
);

-- 部门表
CREATE TABLE IF NOT EXISTS departments (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name VARCHAR(100) NOT NULL,
    code VARCHAR(50),
    parent_id UUID REFERENCES departments(id),
    sort_order INTEGER DEFAULT 0,
    leader_id UUID,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- 会议室表
CREATE TABLE IF NOT EXISTS meeting_rooms (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name VARCHAR(100) NOT NULL,
    code VARCHAR(50) UNIQUE NOT NULL,
    department_id UUID REFERENCES departments(id),
    location VARCHAR(200) NOT NULL,
    floor VARCHAR(50),
    capacity INTEGER NOT NULL,
    is_active BOOLEAN DEFAULT true,
    ai_rules JSONB,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- 摄像头表
CREATE TABLE IF NOT EXISTS cameras (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name VARCHAR(100) NOT NULL,
    code VARCHAR(50) NOT NULL,
    meeting_room_id UUID REFERENCES meeting_rooms(id),
    position_desc VARCHAR(200),
    model VARCHAR(100),
    ip_address VARCHAR(50),
    stream_url VARCHAR(500) NOT NULL,
    resolution VARCHAR(20),
    frame_rate INTEGER,
    status VARCHAR(20) DEFAULT 'offline',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- 预定表
CREATE TABLE IF NOT EXISTS reservations (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    meeting_room_id UUID REFERENCES meeting_rooms(id) ON DELETE CASCADE,
    creator_id UUID REFERENCES users(id),
    title VARCHAR(200) NOT NULL,
    description TEXT,
    start_time TIMESTAMP WITH TIME ZONE NOT NULL,
    end_time TIMESTAMP WITH TIME ZONE NOT NULL,
    status VARCHAR(20) DEFAULT 'confirmed',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- 违规事件表
CREATE TABLE IF NOT EXISTS violations (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    camera_id UUID REFERENCES cameras(id),
    meeting_room_id UUID REFERENCES meeting_rooms(id),
    reservation_id UUID REFERENCES reservations(id),
    violation_type VARCHAR(50) NOT NULL,
    image_url VARCHAR(500) NOT NULL,
    captured_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    status VARCHAR(20) DEFAULT 'pending',
    notes TEXT,
    processed_by UUID REFERENCES users(id),
    processed_at TIMESTAMP WITH TIME ZONE
);

-- 员工表
CREATE TABLE IF NOT EXISTS employees (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID REFERENCES users(id),
    name VARCHAR(50) NOT NULL,
    gender VARCHAR(10),
    birth_date DATE,
    id_card VARCHAR(20),
    phone VARCHAR(20),
    email VARCHAR(100),
    photo_url VARCHAR(500),
    employee_no VARCHAR(50) NOT NULL,
    department_id UUID REFERENCES departments(id),
    position VARCHAR(100),
    level VARCHAR(50),
    hire_date DATE,
    education VARCHAR(50),
    degree VARCHAR(50),
    school VARCHAR(100),
    major VARCHAR(100),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- 培训计划表
CREATE TABLE IF NOT EXISTS training_plans (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name VARCHAR(200) NOT NULL,
    category_id UUID,
    start_time TIMESTAMP WITH TIME ZONE NOT NULL,
    end_time TIMESTAMP WITH TIME ZONE NOT NULL,
    location VARCHAR(200),
    content TEXT,
    objectives TEXT,
    trainer_type VARCHAR(50),
    trainer_name VARCHAR(100),
    status VARCHAR(20) DEFAULT 'draft',
    creator_id UUID REFERENCES users(id),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- 培训记录表
CREATE TABLE IF NOT EXISTS training_records (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    plan_id UUID REFERENCES training_plans(id) ON DELETE CASCADE,
    summary TEXT,
    effectiveness INTEGER,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- 培训素材表
CREATE TABLE IF NOT EXISTS training_materials (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name VARCHAR(200) NOT NULL,
    category VARCHAR(100),
    tags VARCHAR(500),
    file_url VARCHAR(500),
    uploader_id UUID REFERENCES users(id),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- 证书表
CREATE TABLE IF NOT EXISTS certificates (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    employee_id UUID REFERENCES employees(id) ON DELETE CASCADE,
    category_id UUID,
    name VARCHAR(200) NOT NULL,
    cert_number VARCHAR(100) NOT NULL,
    issuing_authority VARCHAR(200),
    issue_date DATE NOT NULL,
    expiry_date DATE,
    status VARCHAR(20) DEFAULT 'valid',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- 第三方企业表
CREATE TABLE IF NOT EXISTS third_party_companies (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name VARCHAR(200) NOT NULL,
    credit_code VARCHAR(50),
    company_type VARCHAR(50),
    contact_person VARCHAR(50),
    contact_phone VARCHAR(20),
    projects TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- 第三方人员表
CREATE TABLE IF NOT EXISTS third_party_personnel (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    company_id UUID REFERENCES third_party_companies(id) ON DELETE CASCADE,
    position_id UUID,
    name VARCHAR(50) NOT NULL,
    gender VARCHAR(10),
    phone VARCHAR(20),
    id_card VARCHAR(20),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- 文件表
CREATE TABLE IF NOT EXISTS files (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name VARCHAR(200) NOT NULL,
    category VARCHAR(50),
    file_type VARCHAR(20),
    size INTEGER,
    storage_path VARCHAR(500),
    uploader_id UUID REFERENCES users(id),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- 操作日志表
CREATE TABLE IF NOT EXISTS operation_logs (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID REFERENCES users(id),
    module VARCHAR(50),
    action VARCHAR(50),
    target_id UUID,
    details JSONB,
    ip_address VARCHAR(50),
    result VARCHAR(20),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- 创建索引
CREATE INDEX IF NOT EXISTS idx_reservations_room_time ON reservations(meeting_room_id, start_time, end_time);
CREATE INDEX IF NOT EXISTS idx_violations_captured_at ON violations(captured_at);
CREATE INDEX IF NOT EXISTS idx_employees_department ON employees(department_id);
CREATE INDEX IF NOT EXISTS idx_certificates_expiry ON certificates(expiry_date);

-- 授予表权限
GRANT ALL ON ALL TABLES IN SCHEMA public TO anon, authenticated, service_role;
GRANT ALL ON ALL SEQUENCES IN SCHEMA public TO anon, authenticated, service_role;
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT ALL ON TABLES TO anon, authenticated, service_role;
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT ALL ON SEQUENCES TO anon, authenticated, service_role;

-- 插入默认角色
INSERT INTO roles (name, code, description) VALUES 
    ('系统管理员', 'admin', '系统管理员，拥有所有权限'),
    ('普通用户', 'user', '普通用户，基本操作权限'),
    ('监控管理员', 'monitor_admin', '监控管理员，管理摄像头和违规事件')
ON CONFLICT (code) DO NOTHING;

-- 插入测试用户 (密码: admin123)
INSERT INTO users (email, password_hash, username) VALUES 
    ('admin@example.com', '$2b$12$FWRfw9uUh/QgcLGmZcR0x.fHUIXW7owMuMIoibKt5vDj3gQSaVX6C', 'admin')
ON CONFLICT (email) DO NOTHING;
